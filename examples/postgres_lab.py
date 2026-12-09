"""Laboratorio PostgreSQL aislado. Nunca utiliza ni borra el esquema public."""
import argparse
import json
import os
import sys
import tempfile
import threading
import unittest
from contextlib import contextmanager, closing
from pathlib import Path
from uuid import uuid4
from app import database


@contextmanager
def isolated_schemas(url):
    if not database.is_postgres_url(url):
        raise ValueError('Configura RAI_TEST_DATABASE_URL para una base de pruebas.')
    if url == os.environ.get('RAI_DATABASE_URL'):
        raise ValueError('Usa una base de pruebas separada de la aplicación.')
    from psycopg import sql
    prefix = 'rai_test_' + uuid4().hex[:16] + '_'
    schemas, connections, mapping = [], [], {}
    mutex = threading.Lock()
    with closing(database.open_postgres(url)) as control:
        def factory(path):
            with mutex:
                key = uuid4().hex if str(path) == ':memory:' else str(Path(path).resolve())
                if key not in mapping:
                    schema = prefix + str(len(schemas))
                    control.raw.execute(sql.SQL('CREATE SCHEMA {}').format(sql.Identifier(schema)))
                    mapping[key] = schema
                    schemas.append(schema)
                db = database.open_postgres(url, schema=mapping[key])
                connections.append(db)
                return db
        if database._test_factory is not None:
            raise RuntimeError('Laboratorio ya activo.')
        database._test_factory = factory
        try:
            yield control
        finally:
            database._test_factory = None
            for db in connections:
                db.close()
            for schema in reversed(schemas):
                if not schema.startswith(prefix):
                    raise RuntimeError('Esquema ajeno al laboratorio.')
                control.raw.execute(sql.SQL('DROP SCHEMA {} CASCADE').format(sql.Identifier(schema)))


def suite_items(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from suite_items(item)
        else:
            yield item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=Path('docs/evidencias/postgresql_local'))
    parser.add_argument('--skip-load', action='store_true', help='Solo diagnóstico; no acreditar carga.')
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    url = os.environ.get('RAI_TEST_DATABASE_URL', '')
    with isolated_schemas(url) as control:
        version = database.version_info(control)
        print('Motor de pruebas:', version)
        suite = unittest.defaultTestLoader.discover('tests')
        # Estas cuatro pruebas son específicamente del busy_timeout de SQLite.
        items = list(suite_items(suite))
        excluded = [t.id() for t in items if 'test_reservation_lock.' in t.id()]
        selected = unittest.TestSuite(t for t in items if t.id() not in excluded)
        with (out/'suite.txt').open('w', encoding='utf-8') as log:
            class Tee:
                def write(self, value):
                    sys.stdout.write(value)
                    log.write(value)
                def flush(self):
                    sys.stdout.flush()
                    log.flush()
            result = unittest.TextTestRunner(stream=Tee(), verbosity=2).run(selected)
        summary = dict(engine=version, executed=result.testsRun, failures=len(result.failures),
                       errors=len(result.errors), skipped=len(result.skipped),
                       expected_failures=len(result.expectedFailures), unexpected_successes=len(result.unexpectedSuccesses),
                       passed=result.testsRun-len(result.failures)-len(result.errors)-len(result.skipped)-len(result.expectedFailures)-len(result.unexpectedSuccesses),
                       excluded_sqlite_specific=excluded)
        (out/'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
        if not result.wasSuccessful() or result.skipped or result.expectedFailures:
            raise SystemExit(1)
        from examples.revision_veronica import run as revision
        from examples.load_fabian import run as load
        rv = revision()
        (out/'revision_veronica.json').write_text(json.dumps(rv, ensure_ascii=False, indent=2), encoding='utf-8')
        for case in rv['cases']:
            print(case['id'], case['result'])
        if len(rv['cases']) != 8 or any(c['result'] != 'PASS' for c in rv['cases']):
            raise SystemExit(1)
        from examples.comprobacion_cierre import run as final_review
        final_report = final_review(out/'cierre_final')
        if len(final_report['cases']) != 7 or any(c['result'] != 'PASS' for c in final_report['cases']):
            raise SystemExit(1)
        if not args.skip_load:
            for index in (1, 2):
                with tempfile.TemporaryDirectory() as tmp:
                    report = load(Path(tmp)/'load.sqlite3')
                (out/f'carga_{index}.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
                for name, metric in report['metrics'].items():
                    print(name, {k:v for k,v in metric.items() if k != 'samples'})
                print('Integridad:', report['integrity'])
                if not report['integrity']['consistent'] or any(m['failed'] for m in report['metrics'].values()):
                    raise SystemExit(1)
        print('Evidencias:', out)


if __name__ == '__main__':
    try:
        main()
    except database.DB_ERRORS:
        raise SystemExit('Fallo PostgreSQL: revisa el servicio y los registros locales sin exponer la URL.')
