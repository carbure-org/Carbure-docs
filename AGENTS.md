# AGENTS.md

Rules for coding agents and contributors on Carbure-docs (same conventions as
[Carbure](https://github.com/carbure-org/Carbure/blob/main/AGENTS.md)).

## Project

MkDocs site (Material theme, mkdocs-static-i18n) published on
[carbure.org](https://carbure.org/) by GitHub Pages. It is both the **documentation of the
features** for the users and the **reference specification** of every Carbure repository
(server and portal, API, data model, security, mobile apps, YunoHost package, Carbure
Push, ScamPrint): a change of behavior in one of them updates the page concerned here, in
a pull request linked to the one of the code. Public repository: nothing private
(credentials, hosts, internal procedures of the private Carbure Push relay) goes here.

## Layout

| Path | Content |
|---|---|
| `docs/<page>.md`, `docs/<page>.en.md` | French page (default, at the root of the site) and its English translation (under `/en/`) |
| `docs/assets/`, `docs/stylesheets/`, `docs/javascripts/` | Images, CSS and scripts of the site (all served locally) |
| `docs/.well-known/` | `apple-app-site-association` (iOS Universal Links) and `assetlinks.json` (Android App Links): hidden directory, published by `include-hidden-files` |
| `docs/llms.txt`, `docs/robots.txt` | Files for the AI agents and the crawlers |
| `docs/<32 hex>.txt` | IndexNow key of carbure.org (public by design: it proves that the site owns it) |
| `docs/changelog.md`, `docs/changelog.en.md` | Changelog of the Carbure releases |
| `docs/requirements.txt` | Pinned ranges of MkDocs and its plugins (Dependabot pip) |
| `mkdocs.yml` | Configuration, navigation (`nav_translations` for the English titles) |
| `overrides/` | Overrides of the Material theme (`main.html`, `partials/`, `sitemap.xml`) and MkDocs hooks (`hooks/`) |
| `tools/check-docs-english.sh` | CI check: every French page has its English version, changed with it |
| `tools/indexnow.py` | Submits the pages changed by a deployment to IndexNow (Bing) |
| `.github/workflows/docs.yml` | Build `--strict` on each pull request, deploy to GitHub Pages from `main`, then IndexNow |

## Commands

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r docs/requirements.txt
mkdocs serve                              # http://127.0.0.1:8000/
mkdocs build --strict --site-dir site     # as the CI: a warning (broken link, missing page) fails
tools/check-docs-english.sh origin/main   # English version of each changed French page
```

## Local environment

- LF line endings.
- Machine-specific notes go in an untracked `CLAUDE.local.md`, not here.

## Writing rules

- **Tests**: the CI of every carbure-org repository runs only the lint and the unit tests
  (and builds). End-to-end tests run only in
  [Carbure-release](https://github.com/carbure-org/Carbure-release), on the complete
  environment (`./run.sh`: every component together, before a release); a component keeps
  its end-to-end tests in its repository, but no CI job of its own runs them.
- Every page exists in French (`page.md`) **and** English (`page.en.md`); a change of a
  French page changes its English version in the same pull request (checked by CI).
  English headings keep the French anchors: `## Title { #titre }`, so that links work in
  both languages.
- A new page is added to `nav` in `mkdocs.yml`, with its English title in
  `nav_translations`.
- **Pages read by the tests of Carbure**: the bank table of `fonctionnalites.md`
  (`BankProfilesTest`: one row per CSV profile of `src/lib/import/banks/`) and the
  ```` ```sql ```` recipes of `insights.md` (`InsightCookbookDocTest`,
  `InsightCookbookTest`). Keep their format; a new bank profile adds its row here first,
  then the pull request of Carbure.
- **No external CDN**: fonts, scripts and images are served locally (Material `privacy`
  plugin, files in `docs/assets/`); YouTube videos are links on a local image.
- `docs/.well-known/` is read by the mobile apps' systems (Universal Links, App Links):
  JSON valid, served without redirection; a change there is coordinated with the app
  concerned.
- Every Carbure release adds its version to `changelog.md` and `changelog.en.md` (newest
  first: features, fixes, security, what to do when upgrading, with the migrations), in a
  pull request of its own.
- **Search engines**: every indexable page has a `title` and a `description` (110 to 160
  characters) in its front matter and one `# ` heading. The structured data (schema.org),
  the dates (last git commit of the page) and the sitemap are generated
  (`overrides/main.html`, `overrides/hooks/seo.py`): nothing to write by hand, except
  `llms.txt` for a new page.
- Site texts are written for the users: French first, plain words, no internal ids;
  commits, comments of `mkdocs.yml` and hooks in English.

## README

Shared by every carbure-org repository:

- `README.md` in English, `README.fr.md` its French version, changed together; a language
  switch at the top of both.
- Header, in this order: icon, title, language switch, tagline, highlights line, call to
  action (demo or store buttons), badges, then the YouTube video of the project if it has
  one (server: the teaser; mobile apps: the mobile video).
- Badges, flat style, in this order: CI (one or more workflows) · version · platform ·
  stack · docs · license.
- Chapters, in this order: Features, the presentation chapters of the project, Getting
  started, its technical chapters, Development, Support, Contributing, License (in French:
  Fonctionnalités, Démarrer, Développement, Assistance, Contribuer, Licence).
- The Carbure README presents the server; each mobile app is presented in its own
  repository; the organization profile (`carbure-org/.github`) presents the whole project.

## Issues, branches, PRs and commits

- Every change starts from an issue (here, or the one of the code repository it documents);
  the PR says `Closes #<n>` or links the pull request of the code.
- Never push to `main` (it deploys the site): branch from `origin/main` as
  `<type>/<issue>-<short-topic>` (e.g. `docs/12-mobile-app-links`).
- PRs are squash-merged and the **PR title becomes the commit of `main`**: it follows
  [Conventional Commits](https://www.conventionalcommits.org/), checked by CI:
  `type(scope): description`
  — English, imperative, lowercase start, no final period (types `feat`, `fix`,
  `security`, `perf`, `refactor`, `docs`, `test`, `ci`, `chore`, `build`, `revert`;
  breaking change `type(scope)!: …`). Most changes here are `docs(<page>): …`.
- Commit messages inside a branch: same format; body = bullet list of changes.
- A PR that takes up someone else's work credits them: the squash commit ends with
  `Co-authored-by: Name <id+login@users.noreply.github.com>`, and the PR body says where
  the work comes from.
- Label the PR with its kind (`documentation`, `enhancement`, `bug`…).

## Definition of done

- `mkdocs build --strict` clean, `tools/check-docs-english.sh` green.
- French and English pages both updated, anchors unchanged (or every link to them fixed).
- The specification matches the behavior of the code it documents (pull request of the
  code linked).
