# Carbure-docs

Documentation de [Carbure](https://github.com/carbure-org/Carbure), le gestionnaire de budget
du foyer libre et auto-hébergé, publiée sur **[carbure.org](https://carbure.org/)**
(anglais sous [/en/](https://carbure.org/en/)).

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
| `specs/` | spécifications internes des projets (non publiées) : [`specs/ios/`](specs/ios/) pour l'app iOS |
| `.github/workflows/docs.yml` | construction (`--strict`) et déploiement sur GitHub Pages |

L'historique vient du dépôt [carbure-org/Carbure](https://github.com/carbure-org/Carbure),
où la documentation vivait jusqu'à la version 1.14.0 : les numéros `carbure-org/Carbure#…`
des messages de commit renvoient aux pull requests de ce dépôt.

## Licence

[MIT](LICENSE), comme Carbure.
