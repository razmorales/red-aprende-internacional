"""Autenticación local del piloto. Las cuentas se aprovisionan desde la consola."""
from app import database
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone
from uuid import uuid4

ROLES = ('international_director', 'country_coordinator', 'site_admin', 'teacher', 'student')
ITERATIONS = 600_000


def initialize(db):
    database.ensure_schema(db, 'auth-v1', _initialize)


def _initialize(db):
    database.schema_script(db, '''
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY, username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL, salt TEXT NOT NULL,
            role TEXT NOT NULL, country TEXT, site_id TEXT,
            active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1))
        );
        CREATE TABLE IF NOT EXISTS login_sessions (
            token_hash TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id),
            expires_at TEXT NOT NULL
        );
    ''')


def create_user(db, username, password, role, country=None, site_id=None, *, user_id=None):
    """Solo aprovisionamiento confiable desde CLI, nunca desde una pantalla pública."""
    from app.groups import SEDES
    if role not in ROLES or not isinstance(username, str) or not username.strip():
        raise ValueError('Usuario y perfil válidos obligatorios.')
    if not isinstance(password, str) or len(password) < 12:
        raise ValueError('Usa una contraseña de al menos 12 caracteres.')
    if role in ('country_coordinator', 'site_admin') and country not in SEDES:
        raise ValueError('El perfil requiere un país válido.')
    if role == 'site_admin' and site_id != SEDES[country][0]:
        raise ValueError('La sede debe pertenecer al país.')
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), bytes.fromhex(salt), ITERATIONS).hex()
    identifier = user_id or str(uuid4())
    with db:
        db.execute('INSERT INTO users(id,username,password_hash,salt,role,country,site_id) VALUES (?,?,?,?,?,?,?)',
                   (identifier, username.strip(), digest, salt, role, country, site_id))
    return identifier


def login(db, username, password):
    row = db.execute('SELECT * FROM users WHERE username=?', (username,)).fetchone()
    salt = row['salt'] if row else '0' * 32
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), bytes.fromhex(salt), ITERATIONS).hex()
    if row is None or not hmac.compare_digest(digest, row['password_hash']) or not row['active']:
        raise PermissionError('Usuario o contraseña incorrectos.')
    token = secrets.token_urlsafe(32)
    expires = (datetime.now(timezone.utc) + timedelta(hours=8)).isoformat()
    with db:
        db.execute('INSERT INTO login_sessions VALUES (?,?,?)',
                   (hashlib.sha256(token.encode()).hexdigest(), row['id'], expires))
    return token


def resolve(db, token):
    if not isinstance(token, str):
        raise PermissionError('Inicia sesión para continuar.')
    row = db.execute('''SELECT u.id,u.username,u.role,u.country,u.site_id,u.active
        FROM users u JOIN login_sessions s ON s.user_id=u.id
        WHERE s.token_hash=? AND s.expires_at>? AND u.active=1''',
        (hashlib.sha256(token.encode()).hexdigest(), datetime.now(timezone.utc).isoformat())).fetchone()
    if row is None:
        raise PermissionError('La sesión venció o fue cerrada.')
    actor = dict(row)
    actor['active'] = bool(actor['active'])
    return actor


def logout(db, token):
    with db:
        db.execute('DELETE FROM login_sessions WHERE token_hash=?', (hashlib.sha256(token.encode()).hexdigest(),))
