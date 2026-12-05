"""Utilidades de pruebas compatibles con ambos motores."""
import json
from app import database


def snapshot(db):
    if not database.is_postgres(db):
        return list(db.iterdump())
    tables = [r[0] for r in db.execute(
        "SELECT tablename FROM pg_tables WHERE schemaname=current_schema() ORDER BY tablename")]
    result = []
    for table in tables:
        quoted = '"' + table.replace('"', '""') + '"'
        rows = [json.dumps(dict(row), sort_keys=True, ensure_ascii=False)
                for row in db.execute('SELECT * FROM '+quoted)]
        result.append((table, sorted(rows)))
    # Se verifican registros; las secuencias PG admiten saltos tras rollback.
    return result


def fail_write(db, name, table, event, condition=None):
    # Los identificadores/condiciones proceden exclusivamente de pruebas fijas.
    if database.is_postgres(db):
        body = ("IF " + condition + " THEN RAISE EXCEPTION 'fallo' USING ERRCODE = '23514'; END IF;"
                if condition else "RAISE EXCEPTION 'fallo' USING ERRCODE = '23514';")
        with db:
            db.execute(f"CREATE FUNCTION {name}() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN {body} RETURN NEW; END; $$")
            db.execute(f"CREATE TRIGGER {name} BEFORE {event} ON {table} FOR EACH ROW EXECUTE FUNCTION {name}()")
    else:
        when = ' WHEN ' + condition if condition else ''
        with db:
            db.execute(f"CREATE TRIGGER {name} BEFORE {event} ON {table}{when} BEGIN SELECT RAISE(ABORT,'fallo'); END")
