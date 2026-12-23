# 🧪 Testes

## Rodar os testes

Com o projeto preparado pelo [setup.md](../../../setup.md):

```bash
.venv/bin/python manage.py test
```

No Windows: `.venv\Scripts\python manage.py test`.

O resultado esperado termina em `OK`. Com o SQLite, aparece `OK (skipped=1)`, porque o teste de cadastros simultâneos só roda no PostgreSQL. A mensagem `Forbidden (Permission denied)` no meio também é esperada: um teste confirma que pessoas sem permissão são barradas.

## Verificar o estilo do código

```bash
.venv/bin/pre-commit run
```

O comando confere os arquivos já adicionados com `git add`. Depois de `pre-commit install`, ele roda sozinho a cada commit.

## Quando escrever um teste

- **Correção de erro:** um teste que falhava antes da correção.
- **Página com dados de associados:** testes de visitante sem login e de usuário sem permissão.
- **Regra nova:** um caso que funciona e um que deve ser recusado.

Os testes do cadastro ficam em [`associados/tests.py`](../../../associados/tests.py). Use somente dados fictícios.

Os mesmos testes rodam a cada pull request. Veja [Processo de Pull Requests](../workflow/pull-request-process.md).
