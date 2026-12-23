# 🌿 Estratégia de Branches

O projeto usa um fluxo simples: uma branch principal, a `main`, e branches curtas para cada mudança. Não existe branch `develop`.

## A branch `main`

A `main` guarda a versão mais recente e precisa estar sempre funcionando. Ela é protegida:

- toda mudança entra por pull request;
- os quatro testes automáticos precisam passar;
- a responsável pelo código, definida em [`.github/CODEOWNERS`](../../../.github/CODEOWNERS), precisa aprovar;
- um commit novo depois da aprovação exige outra aprovação;
- ninguém pode reescrever o histórico (`push --force`) nem apagar a branch.

## Nome das branches

```text
tipo/descricao-breve
```

Use letras minúsculas, sem espaços nem acentos, com palavras separadas por hífen. O tipo é o mesmo da [Convenção de Commits](commit-conventions.md).

| Exemplo | Para quê |
| --- | --- |
| `feat/filtro-associados` | Funcionalidade nova |
| `fix/validacao-cpf` | Correção de erro |
| `docs/guia-docker` | Documentação |
| `security/permissao-documentos` | Melhoria de segurança |

Para uma **falha de segurança ainda não divulgada**, não crie branch pública: siga a [Política de Segurança](../../../SECURITY.md).

## Ciclo de uma branch

1. **Atualize a `main` antes de começar.** Em um fork:

   ```bash
   git switch main
   git pull --ff-only upstream main
   ```

   Se você clonou o repositório original, use `origin` no lugar de `upstream`.

2. **Crie a branch:**

   ```bash
   git switch -c feat/filtro-associados
   ```

3. **Se a `main` avançar enquanto você trabalha**, traga as novidades para a sua branch:

   ```bash
   git fetch upstream
   git merge upstream/main
   ```

4. **Abra o pull request** seguindo o [Processo de Pull Requests](pull-request-process.md).

5. **Depois do merge, apague a branch:**

   ```bash
   git switch main
   git pull --ff-only upstream main
   git branch -d feat/filtro-associados
   ```

Prefira branches que durem poucos dias. Quanto mais tempo separada, maior a chance de conflito.

## Correções urgentes

Correção urgente segue o mesmo caminho: branch `fix/...`, pull request e testes. Ela só passa na frente na fila de revisão.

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
