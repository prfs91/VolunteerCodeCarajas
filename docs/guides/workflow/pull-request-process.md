# 🔀 Processo de Pull Requests

## Antes de abrir

- [ ] A branch saiu da `main` atualizada e trata de um assunto só.
- [ ] Os testes passam no seu computador: `.venv/bin/python manage.py test`.
- [ ] Nenhum dado real, senha, `.env`, banco de dados ou documento está no envio.
- [ ] A documentação e o [CHANGELOG](../../../CHANGELOG.md) acompanham a mudança, quando for o caso.

Ainda não terminou? Abra como **Draft pull request** (rascunho).

## Ao abrir

1. Confira se o destino é a `main` de `prfs91/VolunteerCodeCarajas`.
2. Use no título o formato da [Convenção de Commits](commit-conventions.md), por exemplo `🐛 fix(associados): corrige validação do CPF`.
3. Preencha o modelo que aparece na tela.
4. Se o pull request resolve uma issue, escreva `Closes #123`, para ela fechar sozinha no merge.

## Verificações automáticas

| Verificação | O que confere |
| --- | --- |
| `testes` | Testes com PostgreSQL, migrações em dia e falhas conhecidas nas dependências |
| `sistemas` (Linux, Windows e macOS) | Testes nos três sistemas |

Se alguma falhar, clique em **Details** para ver o motivo, corrija e envie outro commit na mesma branch. Na primeira contribuição a partir de um fork, os testes podem esperar uma liberação da responsável.

## Revisão

- A aprovação de [@prfs91](https://github.com/prfs91) é obrigatória. Outras pessoas podem revisar e comentar.
- O projeto é voluntário. Se não houver resposta em 7 dias, deixe um comentário no pull request.
- Responda aos comentários e envie as correções como commits novos. Isso pede uma nova aprovação.
- Quem revisa comenta o código, não a pessoa, e explica o motivo do que pede.

### O que quem revisa confere

- [ ] A mudança faz o que a descrição diz, e há teste para ela.
- [ ] Páginas com dados de associados exigem login e permissão.
- [ ] Não há dados reais nem senhas, inclusive nas imagens.
- [ ] Telas novas funcionam com teclado e leitor de tela, e têm bom contraste.
- [ ] Mudanças em `.github/workflows/` e em dependências foram lidas com atenção extra.

## Merge

A responsável faz o merge depois da aprovação e com todos os testes verdes. Em seguida, a branch pode ser apagada.

**Pull requests da própria responsável:** o GitHub não permite aprovar o próprio pull request. Nesse caso, ela pode usar a opção de ignorar a exigência de aprovação, sempre por pull request e só com os testes verdes.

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
