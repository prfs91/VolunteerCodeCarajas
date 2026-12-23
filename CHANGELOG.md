# 📋 CHANGELOG

Todas as mudanças significativas neste projeto serão documentadas neste arquivo.

O formato segue parcialmente o padrão [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

### Added

- Política de Segurança (`SECURITY.md`) e avisos de terceiros (`THIRD_PARTY_NOTICES.md`).
- Formulários de issue e modelo de pull request, exibidos pelo próprio GitHub.
- Guias de branches, de pull requests e de testes.
- Fotos de quem contribuiu nos dois READMEs.
- `iniciar.py`, que prepara e inicia o projeto no Linux, no Windows e no macOS.
- Testes automáticos a cada pull request e avisos do Dependabot.

### Changed

- Guia de Contribuição, Código de Conduta, Convenção de Commits e guia de clonagem revisados.
- A convenção passa a usar `tipo(escopo):`, sem espaço, e tem menos tipos.

### Fixed

- Erro que impedia o terceiro cadastro do ano.
- Página inicial, que não abria por causa de uma tag quebrada em duas linhas.

### Removed

- Automação da lista de contribuidores, substituída por uma imagem que se atualiza sozinha.
- Automação da data nos documentos, que falhava por causa do token. O GitHub já mostra a data de cada arquivo.

### Security

- Lista, cadastro e documentos de associados exigem login e permissão.
- Documentos enviados ficam fora da pasta do código.
- A senha do banco não aparece mais no terminal.

---

## [2025-04-15] - Model and Form Expansion & Admin and Template Improvements

### Added

- Created `CHANGELOG.md` to track changes.
- Created `base.html` with global layout and Bootstrap integration.

### Changed

- Expanded the `Associado` model in the `associados` app to include legal, accessibility, and socioeconomic data fields.
- Expanded the `form.py` to include all new fields added to the `Associado` model, grouped by categories (personal data, contact and address, disability details, legal documentation, legal guardian, and socioeconomic information) to improve data collection.
- Refactored `cadastrar.html` to extend `base.html` and apply Bootstrap styling.
- Refactored `lista.html` to extend `base.html` and apply Bootstrap styling.
- Set the global template directory in `settings.py` by updating `TEMPLATES['DIRS']` to include `[BASE_DIR / 'templates']`.
- Improved the `Associado` admin interface by extending the list display, adding filters (e.g., by disability type, sex, marital status), and making key fields (like `data_entrada` and `numero_associado`) read-only.
- Fixed migration issues to reflect the addition and changes of fields in the `Associado` model.
- Adjusted tests to correctly verify the behavior of the `Associado` model with the new fields.
- Fixed an error in the `save` method of the `Associado` model when generating the automatic number for an associate.
- Removed the non-editable `data_entrada` field from the form and adjusted its template to display it as read-only.
- Refactored view logic: fixed the use of `request.FILES`, added missing redirect import, and implemented success messages.
- Updated `requirements.txt` with the latest dependencies from the environment.

### Fixed

- Corrected environment activation path in `start.ps1`.

### Removed

- Nothing removed in this version.
