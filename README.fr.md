<p align="center">
  <img src="https://raw.githubusercontent.com/carbure-org/Carbure/main/portal/icon.png" alt="Carbure" width="96">
</p>

<h1 align="center">Carbure-docs</h1>

<p align="center">
  <a href="README.md">English</a> · <strong>Français</strong>
</p>

<p align="center">
  <strong>La documentation de Carbure.</strong><br>
  Le site <a href="https://carbure.org/">carbure.org</a> de <a href="https://github.com/carbure-org/Carbure">Carbure</a>,
  le gestionnaire de budget du foyer libre et auto-hébergé, en français et en anglais.
</p>

<p align="center">
  <strong>📖 Un guide pour chaque écran · 📐 La spécification de référence · 🌍 Français et anglais</strong>
</p>

<p align="center">
  <a href="https://carbure.org/"><strong>▶ Lire la documentation</strong></a>
</p>

<p align="center">
  <a href="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml"><img src="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://github.com/carbure-org/Carbure-docs/commits/main"><img src="https://img.shields.io/github/last-commit/carbure-org/Carbure-docs?label=mise%20%C3%A0%20jour" alt="Dernière mise à jour"></a>
  <a href="https://carbure.org/"><img src="https://img.shields.io/badge/GitHub_Pages-carbure.org-222222?logo=github&logoColor=white" alt="GitHub Pages"></a>
  <a href="https://squidfunk.github.io/mkdocs-material/"><img src="https://img.shields.io/badge/MkDocs-Material-526CFE?logo=materialformkdocs&logoColor=white" alt="MkDocs Material"></a>
  <a href="https://carbure.org/"><img src="https://img.shields.io/badge/docs-carbure.org-EF4860" alt="Documentation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="Licence MIT"></a>
</p>

## Fonctionnalités

Le site est à la fois la **documentation des fonctionnalités** pour l'utilisateur et la
**spécification de référence** du projet (serveur, portail, API, applications mobiles) :
une évolution de comportement d'un dépôt Carbure met à jour la page concernée ici.

- 🚀 **Démarrer** : installation avec Docker, sur un NAS Synology ou YunoHost,
  configuration, mises à jour.
- 🖥️ **Chaque écran** du portail web et des applications mobiles, avec ses captures.
- 🔌 **Pour les développeurs** : API REST, serveur MCP, modèle de données, architecture,
  sécurité.
- ❓ **Assistance** : FAQ, banques prises en charge, comparatif avec les autres outils.

## Démarrer

Lisez le site sur **[carbure.org](https://carbure.org/)** (français à la racine, anglais
sous [/en/](https://carbure.org/en/)). Chaque page vient du dossier `docs/` de ce dépôt.

## Contenu

| Chemin | Contenu |
|---|---|
| `docs/` | pages (FR + EN), images, `.well-known/` (liens universels des apps iOS et Android) |
| `mkdocs.yml` | configuration du site |
| `overrides/` | surcharges du thème Material et hooks MkDocs |
| `.github/workflows/docs.yml` | construction (`--strict`) et déploiement sur GitHub Pages |

Site [MkDocs](https://www.mkdocs.org/) avec le thème Material et mkdocs-static-i18n :
chaque page française `docs/page.md` a sa traduction anglaise `docs/page.en.md`
(vérifié en CI par `tools/check-docs-english.sh`) ; les titres anglais gardent les ancres
françaises (`## Title { #titre }`).

L'historique vient du dépôt [carbure-org/Carbure](https://github.com/carbure-org/Carbure),
où la documentation vivait jusqu'à la version 1.14.0 : les numéros `carbure-org/Carbure#…`
des messages de commit renvoient aux pull requests de ce dépôt.

## Développement

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r docs/requirements.txt
mkdocs serve        # http://127.0.0.1:8000/
```

## Assistance

<p>
  <a href="https://discord.gg/QsxYw4Rx9D"><img src="https://img.shields.io/badge/Discord-Rejoindre%20le%20serveur-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Rejoindre le serveur Discord de Carbure"></a>
  <a href="https://www.youtube.com/@carbure-org"><img src="https://img.shields.io/badge/YouTube-Voir%20les%20vid%C3%A9os-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="Voir les vidéos de Carbure sur YouTube"></a>
</p>

Questions et entraide sur le [Discord](https://discord.gg/QsxYw4Rx9D). Une page fausse, peu
claire ou manquante ? [Ouvrez une issue](https://github.com/carbure-org/Carbure-docs/issues).

## Contribuer

Les pull requests sont les bienvenues : lisez [AGENTS.md](AGENTS.md) (règles d'écriture,
traduction anglaise, conventions). Si Carbure vous est utile, une ⭐ sur le
[dépôt principal](https://github.com/carbure-org/Carbure) aide d'autres personnes à le
découvrir.

## Licence

[MIT](LICENSE) © Ludovic Toinel, comme Carbure.
