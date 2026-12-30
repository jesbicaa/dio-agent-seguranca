"""Login VULNERÁVEL de propósito. Apenas para estudo local."""
import sqlite3


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")
    return banco


def login(banco, nome, senha):
    # Falha: o que a pessoa digita vira parte do comando SQL.
    sql = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return banco.execute(sql).fetchone() is not None


if __name__ == "__main__":
    ok = login(criar_banco(), input("Usuário: "), input("Senha: "))
    print("Acesso liberado" if ok else "Acesso negado")
