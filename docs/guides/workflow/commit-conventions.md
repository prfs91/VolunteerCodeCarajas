# 🧭 Convenção de Commits

Um histórico padronizado mostra o que mudou, onde e por quê. O projeto segue o [Conventional Commits 1.0.0](https://www.conventionalcommits.org/pt-br/v1.0.0/), com um emoji no início.

> A regra vale para commits novos. O histórico antigo não deve ser reescrito.

## 📝 Formato

```text
emoji tipo(escopo): descrição

Corpo opcional: por que a mudança foi feita.

Rodapé opcional: Closes #123
```

- **Tipo:** um dos listados na tabela abaixo, em minúsculas.
- **Escopo (opcional):** a parte afetada, sem espaço antes dos parênteses. Exemplos: `associados`, `docker`, `readme`.
- **Descrição:** em português, com o verbo no presente ("adiciona", "corrige"), sem ponto final.
- **Tamanho:** procure manter o título em até 72 caracteres.
- **Corpo:** separado do título por uma linha em branco.

## 📦 Tipos

| Emoji | Tipo | Quando usar | Exemplo |
| --- | --- | --- | --- |
| ✨ | `feat` | Funcionalidade nova | `✨ feat(associados): adiciona filtro por status` |
| 🐛 | `fix` | Correção de erro | `🐛 fix(associados): corrige validação do CPF` |
| 🔒 | `security` | Melhoria de segurança | `🔒 security(documentos): exige permissão para abrir laudos` |
| 📚 | `docs` | Documentação | `📚 docs(setup): explica uso com Docker` |
| 💄 | `ui` | Aparência das telas | `💄 ui(home): melhora contraste do texto` |
| ♻️ | `refactor` | Reorganização sem mudar o comportamento | `♻️ refactor(forms): simplifica validações` |
| 📈 | `perf` | Desempenho | `📈 perf(associados): reduz consultas na lista` |
| 🎨 | `style` | Formatação do código, sem mudar a lógica | `🎨 style: ordena imports` |
| ✅ | `test` | Testes | `✅ test(associados): cobre cadastro sem login` |
| 📦 | `build` | Dependências e Docker | `📦 build: atualiza Django para 5.2.20` |
| ⚙️ | `ci` | Automações do GitHub Actions | `⚙️ ci: roda testes no Windows` |
| 🔧 | `chore` | Manutenção que não cabe nos outros tipos | `🔧 chore: atualiza .gitignore` |
| ⏪ | `revert` | Desfazer um commit | `⏪ revert: desfaz filtro por status` |

Os commits do Dependabot usam o formato dele, `build(deps): ...`, e não precisam de ajuste.

### Tipos antigos

Para reduzir dúvidas, tipos parecidos foram reunidos:

| Antes | Agora |
| --- | --- |
| `add` | `feat`, `docs` ou `test`, conforme o conteúdo |
| `remove`, `delete`, `structure` | `refactor`, ou `feat` se o comportamento mudar |
| `upgrade`, `downgrade`, `docker` | `build` |
| `config` | `ci` ou `chore` |
| `deploy` | `chore` |
| `WIP` | O tipo final, em um pull request marcado como rascunho |

## 💥 Mudança incompatível

Quando a mudança exige alguma ação de quem já usa o sistema, coloque `!` antes dos dois-pontos e explique no rodapé:

```text
📦 build!: exige Python 3.11 ou mais novo

BREAKING CHANGE: atualize o Python antes de rodar o iniciar.py.
```

## 🔥 Um assunto por commit

Commits pequenos são mais fáceis de revisar e de desfazer.

**Evite:**

```text
✨ feat: adiciona cadastro, corrige login e reorganiza formulário
```

**Prefira:**

```text
✨ feat(associados): adiciona data de nascimento ao cadastro
🐛 fix(login): corrige mensagem de senha inválida
♻️ refactor(forms): simplifica validações
```

## ↩️ Commits de merge e de reversão

- **Merge:** a mensagem automática do Git ou do GitHub pode ser mantida.
- **Reversão:** use `git revert`, que preserva o histórico, e ajuste o título para o formato acima.

## 🖊️ Como escrever

Para um título simples:

```bash
git commit -m "🐛 fix(associados): corrige validação do CPF"
```

Para incluir o corpo, rode `git commit` sem `-m`. O editor abre, e você escreve o título, uma linha em branco e a explicação:

```text
🐛 fix(associados): corrige validação do CPF

O formulário aceitava CPF com todos os dígitos iguais.

Closes #123
```

O nome das branches usa os mesmos tipos. Veja a [Estratégia de Branches](branching-strategy.md).

## ✅ Antes do commit

- [ ] O commit trata de um assunto só.
- [ ] O tipo e o emoji combinam com a mudança.
- [ ] O `git status` não mostra `.env`, banco de dados nem documentos.
- [ ] Não há dados de pessoas reais no código nem na mensagem.

---

<p align="center">
  📚 Este documento integra a documentação oficial do projeto <strong>VolunteerCodeCarajas</strong>.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/robertaferreira91/" target="_blank"><img width="25" height="25" title="LinkedIn" src="https://img.icons8.com/?size=100&id=xuvGCOXi8Wyg&format=png&color=000000"/></a>
  <a href="mailto:pamellaferreira.si@gmail.com" target="_blank"><img width="25" height="25" title="Gmail" src="https://img.icons8.com/?size=100&id=P7UIlhbpWzZm&format=png&color=000000"/></a>
  <a href="https://wa.me/5594992797521?text=Ol%C3%A1%21%20Encontrei%20seu%20contato%20atrav%C3%A9s%20do%20GitHub%20e%20gostaria%20de%20conversar%20com%20voc%C3%AA.%20Podemos%20falar%20um%20pouquinho%3F" target="_blank"><img width="25" height="25" title="WhatsApp" src="https://img.icons8.com/?size=100&id=16713&format=png&color=000000"/></a>
  <a href="https://github.com/prfs91" target="_blank"><img width="25" height="25" title="GitHub" src="https://img.icons8.com/?size=100&id=bVGqATNwfhYq&format=png&color=000000"/></a><br>
  <strong>🔖 Licença:</strong> MIT License <br>
  © 2025 - Roberta Ferreira
</p>

---

<p align="right">
  <strong>📅 Última atualização:</strong> 23/12/2026
</p>
