---
title: "Free alternative to Linxo and Bankin', no ads"
description: "Carbure, the open source alternative to Linxo and Bankin': French banks, budgets, mobile apps. Free, no ads, your data stays at home."
icon: material/swap-horizontal
---

# Alternative to Linxo and Bankin'

Linxo and Bankin' are the best-known budget apps in France: they gather your bank
accounts, categorize your spending and track your budgets. **Carbure** does the same, with
three differences: it is **free with no restriction**, **without ads**, and your data stays
**on your own server**.

## At a glance

| | **Carbure** | **Linxo** | **Bankin'** |
|---|---|---|---|
| Price | Free, every feature | Free with ads; paid Premium | Free with ads; paid Bankin' Plus and Pro |
| Ads | ➖ none | ✅ in the free version | ✅ in the free version |
| Where your data lives | On **your** server, NAS or mini PC | At the vendor | At the vendor |
| Bank connection | Direct, from your server, with [woob](banques.md) | The vendor's aggregator (PSD2) | The vendor's aggregator (PSD2) |
| Source code | ✅ open source, MIT license | ➖ | ➖ |
| iPhone and Android apps | ✅ native, free | ✅ | ✅ |
| Budgets per category, trends | ✅ | ✅ | ✅ |
| Categorization rules | ✅ your keywords or conditions (label, amount), suggested after a manual choice | ⚠️ automatic, customizable | ⚠️ automatic, customizable |
| Household of several people | ✅ shared accounts, each with their own sign-in, read-only profile | ⚠️ | ⚠️ |
| Custom indicators | ✅ SQL [insights](insights.md) | ➖ | ➖ |
| AI agent (Claude, ChatGPT…) | ✅ built-in [MCP server](mcp.md) | ➖ | ➖ |
| Installation | Self-hosted (Docker, Synology, YunoHost) | Nothing to install | Nothing to install |

Based on the public offers of Linxo and Bankin' in December 2026 (Linxo Premium around
€4 a month, Bankin' Plus around €40 a year). A mistake? Report it in an
[issue](https://github.com/carbure-org/Carbure/issues).

## Why choose Carbure

- **Free for good.** No premium plan, no locked feature, no ads: Carbure is free software.
  The only cost is the machine that runs it, often a NAS or a mini PC you already have.
- **Your data at home.** Your transactions are in your database, on your machine. Neither
  the vendor nor an aggregator sees them: nobody is there to analyze them, sell them or
  have them stolen.
- **French banks.** woob, the free software Carbure uses, covers the major French banks and
  online banks: see the [supported banks](banques.md). For the others, statement import
  (OFX, QIF, CSV, CAMT.053) recognizes the exports of many banks.
- **Made for the household.** Shared accounts, categories and budgets; each person has
  their own sign-in, language, alerts and phone.
- **Beyond tracking.** Money flow of the month, trends over several years, indicators
  computed by your own queries, and an AI agent that answers "how much did I spend on
  groceries this year?", read-only.

## What Carbure does not do (yet)

To be fair, Linxo and Bankin' keep some advantages:

- **Nothing to install**: Carbure is self-hosted. With Docker or on a Synology NAS, allow a
  quarter of an hour; the [online demo](https://demo.carbure.org/portal/) lets you try it first.
- **A single currency** per installation, no **savings goals**, no bill schedule and no
  balance forecast.
- **No transfers** from the app: Carbure follows your accounts, read-only.

The full list is in the [known limitations](fonctionnalites.md#limites-connues).

## Moving from Linxo or Bankin' to Carbure

1. **Install Carbure**: [with Docker](installation.md), on a [Synology NAS](synology.md) or
   with [YunoHost](yunohost.md). A wizard in the browser completes the installation.
2. **Connect your banks** from the portal: see
   [French bank synchronization](banques.md).
3. **Bring your history**: download the statements of the past months from your bank's
   website (OFX preferably) and import them; duplicates of the transactions already
   synchronized are flagged.
4. **Install the** [iPhone and Android apps](applications-mobiles.md) and turn on the
   notifications.

A question? The [FAQ](faq.md) and the [Discord](assistance.md) are there for that.
