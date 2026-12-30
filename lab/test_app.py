"""Compara o login vulnerável com o corrigido (banco em memória)."""
import app
import app_corrigido

INJECAO = "admin' --"

assert app.login(app.criar_banco(), INJECAO, "errada"), "a falha deveria existir"
print("app.py: SQL Injection confirmado")

banco = app_corrigido.criar_banco()
assert not app_corrigido.login(banco, INJECAO, "errada")
assert not app_corrigido.login(banco, "admin", "errada")
assert app_corrigido.login(banco, "admin", "senha-de-teste")
print("app_corrigido.py: injeção bloqueada e login válido funcionando")
