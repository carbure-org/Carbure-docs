---
title: "Automatic sync of French banks"
description: "The French banks that Carbure synchronizes every day with woob, without a third-party aggregator: Crédit Agricole, BNP Paribas, BoursoBank, LCL…"
icon: material/bank-outline
---

# French bank synchronization

Carbure fetches the transactions of your accounts at French banks **automatically**, every
day, without you downloading any statement. It does so with [woob](https://woob.tech/), free
software that signs in to your bank's website just as you would, **from your own server**:
no commercial banking aggregator, no cloud between your bank and you.

## Supported banks

woob has a module for each of the banks below (not an exhaustive list, from the
[woob modules](https://gitlab.com/woob/woob/-/tree/master/modules)):

| Type | Banks |
|---|---|
| Major networks | Crédit Agricole, BNP Paribas, Société Générale, LCL, La Banque Postale, Caisse d'Épargne, Banque Populaire, Crédit Mutuel, CIC, Crédit Mutuel de Bretagne, Crédit Mutuel du Sud-Ouest, BRED, Crédit Coopératif, Crédit du Nord, CCF |
| Online banks and neobanks | BoursoBank (Boursorama), Fortuneo, Hello bank!, BforBank, Orange Bank, Ma French Bank, N26, Green-Got |
| Other banks | AXA Banque, Allianz Banque, Milleis, Gan Patrimoine, Barclays, Carrefour Banque, Oney, La Nef |
| Savings, brokerage, cards | Amundi (employee savings), Degiro, Bourse Direct, Yomoni, Nalo, PayPal, American Express, Swile, Edenred |

Carbure follows the accounts that woob finds for each connection: balance, past and
upcoming transactions. When a bank changes its website, woob publishes a fix of its module,
which an administrator installs in one click from the **Accounts** tab of the portal.

!!! tip "Your bank is not in the list?"
    Import its statements: **OFX**, **QIF**, **CSV** or **CAMT.053**. The CSV exports of
    BoursoBank, Crédit Agricole, La Banque Postale, Société Générale, Crédit Mutuel, CIC,
    Caisse d'Épargne, Banque Populaire, BNP Paribas, Fortuneo, N26, Revolut and Qonto are
    recognized as they are. See [Statement import](fonctionnalites.md#import-de-releves-bancaires).

## How it works

1. **Connect the bank**: in the portal, an administrator picks the bank and fills in the
   fields its module asks for (user id, secret code…). If the bank asks for an **approval
   on your phone** (strong authentication), the portal shows it and waits while you approve
   in the bank's app; if the bank sends a **code** (SMS…), it shows a field to type it.
2. **Choose the accounts**: woob lists the accounts of the connection with their balance;
   you tick the ones to follow. A bank can have several connections (personal account,
   joint account, business account).
3. **Synchronize every day**: with Docker, the `SYNC_INTERVAL` variable (`86400` = once a
   day); otherwise a scheduled task, whose ready-made command the portal gives. You can also
   synchronize on demand, from the portal or the [mobile apps](applications-mobiles.md).

On each synchronization, Carbure **cleans the labels** ("FACTURE CARTE DU 040126" becomes
"CB"), **drops the duplicates**, counts a salary received at the end of the month in the
month it pays for, then **categorizes** the new transactions with your rules. It can then
send you a notification: synchronization done, large expense, budget reached. The details
are in [Features](fonctionnalites.md#comptes-bancaires-et-synchronisation).

## Your credentials stay with you

- The bank credentials are handed to **woob**, which keeps them in its own file on **your**
  server, readable by it alone. Carbure does not store them in its database and never
  writes them to the logs.
- No third-party service sees your accounts: no aggregator, no vendor. The Carbure project
  has access neither to your credentials nor to your transactions.
- Deleting a connection makes woob forget its credentials.

See [Security](securite.md) for the details.

## What about Firefly III or Actual Budget?

These open source tools go through **aggregators** (Enable Banking, SimpleFIN,
GoCardless…) to connect to banks: a third-party service, often with an account to create
and sometimes a subscription. Carbure, like Kresus, connects **directly** with woob, which
suits French banks particularly well. See the [comparison](comparatif.md).

## Try it

- The [online demo](https://demo.carbure.org/portal/), with made-up data.
- [Installing with Docker](installation.md), on a [Synology NAS](synology.md) or with
  [YunoHost](yunohost.md): the image includes woob.
