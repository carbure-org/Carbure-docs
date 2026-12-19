# Carbure-docs

Documentation de [Carbure](https://github.com/carbure-org/Carbure), le gestionnaire de budget
du foyer libre et auto-hébergé, publiée sur **[carbure.org](https://carbure.org/)**
(anglais sous [/en/](https://carbure.org/en/)).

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

## Licence

[MIT](LICENSE), comme Carbure.
