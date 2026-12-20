<p align="center">
  <img src="https://raw.githubusercontent.com/carbure-org/Carbure/main/portal/icon.png" alt="Carbure" width="96">
</p>

<h1 align="center">Carbure-docs</h1>

<p align="center">
  <strong>La documentation de Carbure.</strong><br>
  Le site <a href="https://carbure.org/">carbure.org</a> du gestionnaire de budget du foyer libre et
  auto-hébergé <a href="https://github.com/carbure-org/Carbure">Carbure</a>, en français et en
  <a href="https://carbure.org/en/">anglais</a>.
</p>

<p align="center">
  <strong>📖 Guide de chaque écran · 📐 Spécification de référence · 🌍 Français et anglais</strong>
</p>

<p align="center">
  <a href="https://carbure.org/"><strong>▶ Lire la documentation</strong></a>
</p>

<p align="center">
  <a href="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml"><img src="https://github.com/carbure-org/Carbure-docs/actions/workflows/docs.yml/badge.svg" alt="Docs"></a>
  <a href="https://carbure.org/"><img src="https://img.shields.io/badge/site-carbure.org-EF4860" alt="Site : carbure.org"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
</p>

Ce site est à la fois la **documentation des fonctionnalités** pour l'utilisateur et la
**spécification de référence** du projet (serveur, portail, API, applications mobiles) :
une évolution de comportement d'un dépôt Carbure met à jour la page concernée ici.

Site [MkDocs](https://www.mkdocs.org/) avec le thème Material et mkdocs-static-i18n :
chaque page française `docs/page.md` a sa traduction anglaise `docs/page.en.md`
(vérifié en CI par `tools/check-docs-english.sh`) ; les titres anglais gardent les ancres
françaises (`## Title { #titre }`).

## Construire le site en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r docs/requirements.txt
mkdocs serve        # http://127.0.0.1:8000/
```

## Contenu

| Chemin | Contenu |
|---|---|
| `docs/` | pages (FR + EN), images, `.well-known/` (liens universels des apps iOS et Android) |
| `mkdocs.yml` | configuration du site |
| `overrides/` | surcharges du thème Material et hooks MkDocs |
| `.github/workflows/docs.yml` | construction (`--strict`) et déploiement sur GitHub Pages |

L'historique vient du dépôt [carbure-org/Carbure](https://github.com/carbure-org/Carbure),
où la documentation vivait jusqu'à la version 1.14.0 : les numéros `carbure-org/Carbure#…`
des messages de commit renvoient aux pull requests de ce dépôt.

## Contribuer

Une page fausse, peu claire ou manquante ?
[Ouvrez une issue](https://github.com/carbure-org/Carbure-docs/issues), ou proposez une pull
request : lisez [AGENTS.md](AGENTS.md) (règles d'écriture, traduction anglaise, conventions).
Questions et entraide sur le [Discord](https://discord.gg/QsxYw4Rx9D). Si Carbure vous est
utile, une ⭐ sur le [dépôt principal](https://github.com/carbure-org/Carbure) aide d'autres
personnes à le découvrir.

## Licence

[MIT](LICENSE) © Ludovic Toinel, comme Carbure.
