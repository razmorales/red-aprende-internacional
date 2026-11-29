"""Autenticación, revocación y privacidad de las credenciales del piloto."""
import hashlib
import unittest
from app import enrollments, auth


class AuthTests(unittest.TestCase):
    def setUp(self):
        self.db = enrollments.connect(':memory:')
        auth.initialize(self.db)
        self.addCleanup(self.db.close)
        self.identifier = auth.create_user(self.db, 'estudiante', 'Una-clave-local-2026', 'student')

    def test_password_is_salted_and_session_resolves_server_identity(self):
        auth.create_user(self.db, 'otro', 'Una-clave-local-2026', 'student')
        rows = self.db.execute('SELECT password_hash,salt FROM users').fetchall()
        self.assertNotEqual(rows[0]['salt'], rows[1]['salt'])
        self.assertNotEqual(rows[0]['password_hash'], rows[1]['password_hash'])
        token = auth.login(self.db, 'estudiante', 'Una-clave-local-2026')
        actor = auth.resolve(self.db, token)
        self.assertEqual((actor['id'],actor['role'],actor['active']), (self.identifier,'student',True))
        self.assertEqual(self.db.execute('SELECT token_hash FROM login_sessions').fetchone()[0], hashlib.sha256(token.encode()).hexdigest())

    def test_wrong_password_unknown_and_inactive_user_rejected(self):
        for username in ('estudiante', 'inexistente'):
            with self.assertRaises(PermissionError):
                auth.login(self.db, username, 'Contraseña-errónea')
        with self.db:
            self.db.execute('UPDATE users SET active=0')
        with self.assertRaises(PermissionError):
            auth.login(self.db, 'estudiante', 'Una-clave-local-2026')

    def test_logout_revokes_token(self):
        token = auth.login(self.db, 'estudiante', 'Una-clave-local-2026')
        auth.logout(self.db, token)
        with self.assertRaises(PermissionError):
            auth.resolve(self.db, token)

    def test_expired_token_rejected(self):
        token = auth.login(self.db, 'estudiante', 'Una-clave-local-2026')
        with self.db:
            self.db.execute("UPDATE login_sessions SET expires_at='2000-01-01T00:00:00+00:00'")
        with self.assertRaises(PermissionError):
            auth.resolve(self.db, token)

    def test_deactivation_revokes_access_and_role_changes_are_loaded(self):
        token = auth.login(self.db, 'estudiante', 'Una-clave-local-2026')
        with self.db:
            self.db.execute("UPDATE users SET role='teacher'")
        self.assertEqual(auth.resolve(self.db, token)['role'], 'teacher')
        with self.db:
            self.db.execute('UPDATE users SET active=0')
        with self.assertRaises(PermissionError):
            auth.resolve(self.db, token)

    def test_account_scope_validation(self):
        for role, country, site in [('invalid',None,None),('site_admin','MX','MAD'),('country_coordinator',None,None)]:
            with self.assertRaises(ValueError):
                auth.create_user(self.db, 'invalid', 'Una-clave-local-2026', role, country, site)
