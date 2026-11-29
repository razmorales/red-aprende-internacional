"""Cuentas sintéticas sin credenciales utilizables, exclusivamente para pruebas temporales."""


def seed_users(db, pairs):
    with db:
        db.executemany("""INSERT INTO users(id,username,password_hash,salt,role)
            VALUES (?,?,?,?,?)""",
            ((uid, uid, "!fixture-no-login", "0" * 32, role) for uid, role in pairs))
