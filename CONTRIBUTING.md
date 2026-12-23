# 🤝 Guia de Contribuição

Obrigada pelo interesse no **VolunteerCodeCarajas**! Este é um projeto voluntário e de código aberto, e pessoas de qualquer nível de experiência são bem-vindas. 💙

Ao participar, você concorda em seguir o [Código de Conduta](CODE_OF_CONDUCT.md).

## 📂 Formas de contribuir

| Quero... | Por onde ir |
| --- | --- |
| Relatar um erro ou sugerir uma melhoria | [Abra uma issue](https://github.com/prfs91/VolunteerCodeCarajas/issues/new/choose) |
| Tirar uma dúvida ou conversar sobre uma ideia | [Discussions](https://github.com/prfs91/VolunteerCodeCarajas/discussions) |
| Relatar uma falha de segurança | Siga a [Política de Segurança](SECURITY.md). **Não abra uma issue pública** |
| Enviar código ou documentação | Continue neste guia |

Para começar, procure issues com a etiqueta **🌟 primeira contribuição**.

## 🔒 Regras de segurança e privacidade

O sistema lida com dados pessoais e de saúde de pessoas com deficiência. Estas regras valem para código, testes, issues, pull requests e capturas de tela:

1. **Use somente dados fictícios.** Nunca publique nome, CPF, endereço, laudo ou foto de uma pessoa real.
2. **Nunca envie senhas, tokens nem o arquivo `.env`.** Se isso acontecer, troque a senha na hora e avise pela [Política de Segurança](SECURITY.md). Apagar o arquivo em outro commit não resolve, porque ele continua no histórico.
3. **Toda página com dados de associados exige login e permissão**, com um teste que confirme isso.
4. **Dependência nova precisa de justificativa** no pull request, ter licença livre e ser gratuita.

## 🚀 Como enviar uma mudança

Para mudanças grandes, converse antes em uma issue, para ninguém trabalhar à toa. Correções pequenas podem ir direto para o pull request.

1. **Prepare o projeto.** Faça o fork e o clone seguindo [Clonagem do Repositório](docs/guides/setup/cloning-repo.md) e inicie o sistema com o [setup.md](setup.md). Quem tem permissão de escrita pode clonar o repositório original, sem fork.
2. **Ative as verificações automáticas** (só na primeira vez):

   ```bash
   .venv/bin/pre-commit install
   ```

3. **Crie uma branch** a partir da `main` atualizada, conforme a [Estratégia de Branches](docs/guides/workflow/branching-strategy.md):

   ```bash
   git switch -c feat/descricao-breve
   ```

4. **Faça a mudança e rode os testes:**

   ```bash
   .venv/bin/python manage.py test
   ```

5. **Confira o que vai no commit.** O `git status` não pode mostrar `.env`, banco de dados nem documentos:

   ```bash
   git add caminho/do/arquivo
   git status
   git commit -m "✨ feat(associados): adiciona filtro por status"
   ```

   O formato da mensagem está na [Convenção de Commits](docs/guides/workflow/commit-conventions.md).

6. **Envie a branch e abra o pull request** para a `main`:

   ```bash
   git push -u origin feat/descricao-breve
   ```

No Windows, troque `.venv/bin/` por `.venv\Scripts\` nos comandos.

## ✅ O que é preciso para a mudança entrar

- Os quatro testes automáticos passaram: `testes` e `sistemas` no Linux, no Windows e no macOS.
- [@prfs91](https://github.com/prfs91), responsável pelo projeto, aprovou.
- O pull request trata de um assunto só e a documentação acompanha a mudança.
- Mudança de comportamento vem com teste e uma linha no [CHANGELOG](CHANGELOG.md).

O caminho completo, da abertura ao merge, está em [Processo de Pull Requests](docs/guides/workflow/pull-request-process.md).

## 👥 Papéis no projeto

| Papel | O que faz |
| --- | --- |
| **Responsável** ([@prfs91](https://github.com/prfs91)) | Define prioridades, revisa, aprova, faz o merge e cuida da segurança |
| **Colaboradores** (permissão de escrita) | Criam branches no repositório, revisam e comentam. Não fazem merge sem a aprovação da responsável |
| **Contribuidores** (qualquer pessoa) | Abrem issues e enviam pull requests a partir de um fork |

## 📜 Licença

Ao contribuir, você concorda que o seu trabalho seja distribuído sob a [Licença MIT](LICENSE) do projeto.

## 💌 Contato

Para conversar ou ajudar de outras formas, use os contatos no final do [README](README.md).
