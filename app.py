"""Demonstração local de login com SQLite em memória."""

import sqlite3
from contextlib import closing
from getpass import getpass
from hashlib import scrypt
from secrets import compare_digest, token_bytes, token_urlsafe


def open_lab() -> sqlite3.Connection:
    database = sqlite3.connect(":memory:")
    database.execute(
        """CREATE TABLE lab_users (
            username TEXT PRIMARY KEY NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )"""
    )
    return database


def _password_hash(password: str, salt: bytes) -> bytes:
    return scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=5)


def add_lab_user(database: sqlite3.Connection, username: str, password: str) -> None:
    salt = token_bytes(16)
    database.execute(
        "INSERT INTO lab_users (username, salt, password_hash) VALUES (?, ?, ?)",
        (username, salt, _password_hash(password, salt)),
    )


def authenticate(database: sqlite3.Connection, username: str, password: str) -> bool:
    # O SQL é fixo. O SQLite recebe o nome separadamente como um valor.
    user = database.execute(
        "SELECT salt, password_hash FROM lab_users WHERE username = ?",
        (username,),
    ).fetchone()
    if user is None:
        return False

    salt, stored_hash = user
    return compare_digest(_password_hash(password, salt), stored_hash)


def main() -> None:
    demo_user = "Renata D'Ávila"
    demo_password = token_urlsafe(12)
    with closing(open_lab()) as database:
        add_lab_user(database, demo_user, demo_password)
        print("Conta descartável para este exercício local")
        print(f"Usuário {demo_user}")
        print(f"Senha temporária {demo_password}")
        username = input("Usuário: ")
        password = getpass("Senha: ")
        authenticated = authenticate(database, username, password)
        print("Login aceito." if authenticated else "Login recusado.")


if __name__ == "__main__":
    main()
