
import sqlite3
from pathlib import Path
from contextlib import closing
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError, InvalidHashError

PASTA_DADOS = Path(__file__).resolve().parent / "dados"
BANCO_DADOS = PASTA_DADOS / "usuarios.db"

# PasswordHasher utiliza Argon2id por padrão.
ph = PasswordHasher()


def conectar():
    PASTA_DADOS.mkdir(exist_ok=True)
    return sqlite3.connect(BANCO_DADOS)


def preparar_banco():
    with closing(conectar()) as conexao:
        with conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome_usuario TEXT NOT NULL UNIQUE,
                    hash_senha TEXT NOT NULL
                )
            """)


def cadastrar_usuario(nome_usuario, senha):
    preparar_banco()

    hash_senha = ph.hash(senha)

    try:
        with closing(conectar()) as conexao:
            with conexao:
                conexao.execute(
                    "INSERT INTO usuarios (nome_usuario, hash_senha) VALUES (?, ?)",
                    (nome_usuario, hash_senha)
                )
    except sqlite3.IntegrityError:
        raise ValueError("Esse nome de usuário já está cadastrado.")


def realizar_login(nome_usuario, senha):
    preparar_banco()

    with closing(conectar()) as conexao:
        resultado = conexao.execute(
            "SELECT hash_senha FROM usuarios WHERE nome_usuario = ?",
            (nome_usuario,)
        ).fetchone()

    if resultado is None:
        return False

    hash_armazenado = resultado[0]

    try:
        return ph.verify(hash_armazenado, senha)
    except (VerifyMismatchError, VerificationError, InvalidHashError):
        return False


def consultar_hash(nome_usuario):
    preparar_banco()

    with closing(conectar()) as conexao:
        resultado = conexao.execute(
            "SELECT hash_senha FROM usuarios WHERE nome_usuario = ?",
            (nome_usuario,)
        ).fetchone()

    return resultado[0] if resultado else None
