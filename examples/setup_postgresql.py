"""Aprovisionamiento explícito e idempotente de datos ficticios en PostgreSQL."""
import argparse
import json
import os
import secrets
from contextlib import closing
from pathlib import Path
from app import academics, auth, database
from examples.setup_arteaga import ACCOUNTS, seed

DEMO_ACCOUNTS = ACCOUNTS + [
    ('coordinacion_es', 'demo-coord-es', 'country_coordinator', 'ES', None),
    ('administracion_es', 'demo-admin-es', 'site_admin', 'ES', 'MAD'),
]


def pending_accounts(db):
    missing = []
    for username, uid, role, country, site in DEMO_ACCOUNTS:
        rows = db.execute('SELECT id,username,role,country,site_id FROM users WHERE username=? OR id=?',
                          (username, uid)).fetchall()
        expected = dict(id=uid, username=username, role=role, country=country, site_id=site)
        if not rows:
            missing.append((username, uid, role, country, site))
        elif len(rows) != 1 or dict(rows[0]) != expected:
            raise ValueError('Conflicto de cuenta ficticia: ' + username)
    return missing


def seed_demo(db, passwords):
    """Llamar dentro de atomic_write. No restablece contraseñas ni revocaciones."""
    for username, uid, role, country, site in pending_accounts(db):
        auth.create_user(db, username, passwords[username], role, country, site, user_id=uid)
    # Todos los usuarios de seed existen; el valor nunca se usa como contraseña.
    seed(db, 'unused-existing-accounts-only')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--credentials-file', type=Path,
                        default=Path.home()/'.config/rai/demo.credentials.json')
    parser.add_argument('--schema-only', action='store_true')
    args = parser.parse_args()
    url = os.environ.get('RAI_DATABASE_URL', '')
    if not database.is_postgres_url(url):
        raise SystemExit('Configura RAI_DATABASE_URL de PostgreSQL, sin pasarlo por argumentos.')
    with closing(academics.connect(url)) as db:
        if args.schema_only:
            print('Esquema inicializado; no se crearon cuentas.')
            return
        with database.atomic_write(db):
            missing = pending_accounts(db)
            passwords = {row[0]: secrets.token_urlsafe(24) for row in missing}
            if passwords:
                path = args.credentials_file.expanduser().resolve()
                path.parent.mkdir(parents=True, exist_ok=True)
                # No sobrescribir credenciales previas; escribir antes de confirmar.
                fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                with os.fdopen(fd, 'w', encoding='utf-8') as out:
                    json.dump(passwords, out, ensure_ascii=False, indent=2)
                print('Credenciales nuevas guardadas en archivo privado; no se muestran.')
            seed_demo(db, passwords)
        print('Datos ficticios preparados. Las cuentas existentes conservan sus credenciales.')


if __name__ == '__main__':
    try:
        main()
    except database.DB_ERRORS:
        raise SystemExit('Error de base de datos. No se imprimen credenciales ni detalles de conexión.')
