# Fundamentos de segurança

## Conceitos

- **Ativo:** o que precisa ser protegido, como dados, contas e servidores.
- **Vulnerabilidade:** uma fraqueza. Exemplo: um login que monta o SQL juntando textos.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Exemplo: um atacante na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causa.

## Tríade CIA

- **Confidencialidade:** só quem tem permissão acessa a informação.
- **Integridade:** a informação não é alterada indevidamente.
- **Disponibilidade:** o sistema funciona quando é necessário.

## Como avaliar o risco

- **Impacto:** quanto a confidencialidade, a integridade ou a disponibilidade seriam afetadas.
- **Probabilidade:** quão fácil é explorar, considerando a exposição, o acesso exigido e as proteções existentes.
- **Severidade:** a combinação de impacto e probabilidade, pela matriz da skill de análise.

## Referências

- **OWASP Top 10:** lista dos principais riscos em aplicações web.
- **CVE:** identificador público de uma vulnerabilidade específica.
- **MITRE ATT&CK:** base de táticas e técnicas usadas por atacantes. Exemplo: T1190, exploração de aplicação exposta ao público.

## Boas práticas

- Validar toda entrada e usar consultas parametrizadas.
- Guardar senhas com hash próprio para senhas e salt.
- Dar a cada usuário e serviço só o acesso necessário (menor privilégio).
- Manter sistemas e dependências atualizados.
- Não colocar senhas, tokens ou chaves no código.
- Expor apenas as portas e os serviços necessários.
- Usar autenticação em dois fatores, registrar eventos e testar os backups.
