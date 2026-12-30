"""Login corrigido: consulta parametrizada e senha com hash."""
import hashlib
import hmac
import os
import sqlite3


def gerar_hash(senha, salt):
    return hashlib.scrypt(senha.encode(), salt=salt, n=2**14, r=8, p=1)


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (nome TEXT, salt BLOB, hash BLOB)")
    salt = os.urandom(16)
    banco.execute(
        "INSERT INTO usuarios VALUES (?, ?, ?)",
        ("admin", salt, gerar_hash("senha-de-teste", salt)),
    )
    return banco


def login(banco, nome, senha):
    # O "?" faz o banco tratar o texto como dado, nunca como comando.
    linha = banco.execute(
        "SELECT salt, hash FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    if linha is None:
        return False
    salt, esperado = linha
    return hmac.compare_digest(gerar_hash(senha, salt), esperado)


if __name__ == "__main__":
    ok = login(criar_banco(), input("Usuário: "), input("Senha: "))
    print("Acesso liberado" if ok else "Acesso negado")
