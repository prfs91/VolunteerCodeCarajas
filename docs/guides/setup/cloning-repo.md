# 📥 Clonagem do Repositório

## 🛠️ Pré-requisitos

- [Git](https://git-scm.com/downloads)
- Conta no [GitHub](https://github.com/signup)

No Windows, use o **PowerShell** ou o **Git Bash**. No Linux e no macOS, use o terminal do sistema.

## 1. 🍴 Fazer o fork

1. Acesse o [repositório original](https://github.com/prfs91/VolunteerCodeCarajas).
2. Clique em **Fork**, no canto superior direito.
3. Selecione a sua conta como destino.

**Por que fazemos isso?** O fork é uma cópia do projeto na sua conta. Nele, você trabalha sem afetar o repositório original.

> Tem permissão de escrita no repositório? Pule o fork, clone o endereço original e use `origin` no lugar de `upstream` nos passos seguintes.

## 2. 💻 Clonar para a sua máquina

Entre na pasta onde você guarda seus projetos e escolha **uma** das opções, trocando `SEU-USERNAME` pelo seu usuário.

HTTPS, mais simples para começar:

```bash
git clone https://github.com/SEU-USERNAME/VolunteerCodeCarajas.git
```

SSH, para quem já tem uma [chave configurada](https://docs.github.com/pt/authentication/connecting-to-github-with-ssh):

```bash
git clone git@github.com:SEU-USERNAME/VolunteerCodeCarajas.git
```

Depois, entre na pasta do projeto. Os próximos comandos só funcionam dentro dela:

```bash
cd VolunteerCodeCarajas
```

## 3. 🔗 Conectar ao repositório original

```bash
git remote add upstream https://github.com/prfs91/VolunteerCodeCarajas.git
git remote -v
```

**Por que fazemos isso?** O `origin` aponta para o seu fork, e o `upstream`, para o projeto original. É do `upstream` que chegam as novidades.

## 4. 🔄 Manter o fork atualizado

Repita estes comandos antes de começar cada mudança:

```bash
git switch main
git pull --ff-only upstream main
git push origin main
```

**Por que fazemos isso?** O fork não se atualiza sozinho. Os comandos trazem as novidades do projeto original e as enviam para o seu fork. Se o `--ff-only` der erro, a sua `main` tem commits próprios: faça as mudanças sempre em outra branch.

## ✅ Próximos passos

1. [Inicie o projeto](../../../setup.md).
2. Leia o [Guia de Contribuição](../../../CONTRIBUTING.md).
3. Crie a sua branch conforme a [Estratégia de Branches](../workflow/branching-strategy.md).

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
