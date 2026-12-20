<p align="center">
  <img src="https://raw.githubusercontent.com/carbure-org/Carbure/main/portal/icon.png" alt="Carbure" width="96">
</p>

<h1 align="center">Carbure-docs</h1>

<p align="center">
  <strong>English</strong> · <a href="README.fr.md">Français</a>
</p>

<p align="center">
  <strong>The documentation of Carbure.</strong><br>
  The <a href="https://carbure.org/en/">carbure.org</a> site of <a href="https://github.com/carbure-org/Carbure">Carbure</a>,
  the free and self-hosted household budget manager, in English and French.
</p>

<p align="center">
  <strong>📖 A guide for every screen · 📐 The reference specification · 🌍 English and French</strong>
</p>

<p align="center">
  <a href="https://carbure.org/en/"><strong>▶ Read the documentation</strong></a>
</p>

<p align="center">
  <a href="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml"><img src="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://github.com/carbure-org/Carbure-docs/commits/main"><img src="https://img.shields.io/github/last-commit/carbure-org/Carbure-docs?label=updated" alt="Last update"></a>
  <a href="https://carbure.org/en/"><img src="https://img.shields.io/badge/GitHub_Pages-carbure.org-222222?logo=github&logoColor=white" alt="GitHub Pages"></a>
  <a href="https://squidfunk.github.io/mkdocs-material/"><img src="https://img.shields.io/badge/MkDocs-Material-526CFE?logo=materialformkdocs&logoColor=white" alt="MkDocs Material"></a>
  <a href="https://carbure.org/en/"><img src="https://img.shields.io/badge/docs-carbure.org-EF4860" alt="Docs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
</p>

## Features

The site is both the **user documentation** and the **reference specification** of the
project (server, web portal, API, mobile apps): a change of behavior in a Carbure repository
updates the page concerned here.

- 🚀 **Getting started**: installation with Docker, on a Synology NAS or YunoHost,
  configuration, upgrades.
- 🖥️ **Every screen** of the web portal and of the mobile apps, with screenshots.
- 🔌 **For developers**: REST API, MCP server, data model, architecture, security.
- ❓ **Support**: FAQ, supported banks, comparison with the other tools.

## Getting started

Read the site on **[carbure.org](https://carbure.org/en/)** (French at the root, English
under [/en/](https://carbure.org/en/)). Each page has an edit link to its source in this
repository.

## Contents

| Path | Content |
|---|---|
| `docs/` | pages (FR + EN), images, `.well-known/` (universal links of the iOS and Android apps) |
| `mkdocs.yml` | configuration of the site |
| `overrides/` | overrides of the Material theme and MkDocs hooks |
| `.github/workflows/docs.yml` | build (`--strict`) and deployment to GitHub Pages |

[MkDocs](https://www.mkdocs.org/) site with the Material theme and mkdocs-static-i18n: each
French page `docs/page.md` has its English translation `docs/page.en.md` (checked in CI by
`tools/check-docs-english.sh`); English headings keep the French anchors
(`## Title { #titre }`).

The history comes from the [carbure-org/Carbure](https://github.com/carbure-org/Carbure)
repository, where the documentation lived until version 1.14.0: the
`carbure-org/Carbure#…` numbers of the commit messages point to the pull requests of that
repository.

## Development

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r docs/requirements.txt
mkdocs serve        # http://127.0.0.1:8000/
```

## Support

<p>
  <a href="https://discord.gg/QsxYw4Rx9D"><img src="https://img.shields.io/badge/Discord-Join%20the%20server-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Join the Carbure Discord server"></a>
  <a href="https://www.youtube.com/@carbure-org"><img src="https://img.shields.io/badge/YouTube-Watch%20the%20videos-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch the Carbure videos on YouTube"></a>
</p>

Questions and help on [Discord](https://discord.gg/QsxYw4Rx9D). A wrong, unclear or missing
page? [Open an issue](https://github.com/carbure-org/Carbure-docs/issues).

## Contributing

Pull requests are welcome: read [AGENTS.md](AGENTS.md) (writing rules, English
translation, conventions). If Carbure is useful to you, a ⭐ on the
[main repository](https://github.com/carbure-org/Carbure) helps other people discover it.

## License

[MIT](LICENSE) © Ludovic Toinel, like Carbure.
