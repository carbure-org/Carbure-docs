---
title: "Synchronisation automatique des banques françaises"
description: "Les banques françaises que Carbure synchronise chaque jour avec woob, sans agrégateur tiers : Crédit Agricole, BNP Paribas, BoursoBank, LCL, Crédit Mutuel…"
icon: material/bank-outline
---

# Synchronisation des banques françaises

Carbure récupère **automatiquement** les opérations de vos comptes dans les banques
françaises, chaque jour, sans que vous ayez à télécharger de relevé. Il le fait avec
[woob](https://woob.tech/), un logiciel libre qui se connecte au site de votre banque comme
vous le feriez, **depuis votre propre serveur** : aucun agrégateur bancaire commercial,
aucun cloud entre votre banque et vous.

## Banques prises en charge

woob compte un module pour chacune des banques ci-dessous (liste non exhaustive, d'après
les [modules de woob](https://gitlab.com/woob/woob/-/tree/master/modules)) :

| Type | Banques |
|---|---|
| Grands réseaux | Crédit Agricole, BNP Paribas, Société Générale, LCL, La Banque Postale, Caisse d'Épargne, Banque Populaire, Crédit Mutuel, CIC, Crédit Mutuel de Bretagne, Crédit Mutuel du Sud-Ouest, BRED, Crédit Coopératif, Crédit du Nord, CCF |
| Banques en ligne et néobanques | BoursoBank (Boursorama), Fortuneo, Hello bank!, BforBank, Orange Bank, Ma French Bank, N26, Green-Got |
| Autres banques | AXA Banque, Allianz Banque, Milleis, Gan Patrimoine, Barclays, Carrefour Banque, Oney, La Nef |
| Épargne, bourse, cartes | Amundi (épargne salariale), Degiro, Bourse Direct, Yomoni, Nalo, PayPal, American Express, Swile, Edenred |

Carbure suit les comptes que woob trouve pour chaque connexion : solde, opérations passées
et à venir. Quand le site d'une banque change, woob publie un correctif de son module, qu'un
administrateur installe en un clic depuis l'onglet **Comptes** du portail.

!!! tip "Votre banque n'est pas dans la liste ?"
    Importez ses relevés : **OFX**, **QIF**, **CSV** ou **CAMT.053**. Les exports CSV de
    BoursoBank, Crédit Agricole, La Banque Postale, Société Générale, Crédit Mutuel, CIC,
    Caisse d'Épargne, Banque Populaire, BNP Paribas, Fortuneo, N26, Revolut et Qonto sont
    reconnus tels quels. Voir [Import de relevés](fonctionnalites.md#import-de-releves-bancaires).

## Comment ça marche

1. **Connecter la banque** : dans le portail, un administrateur choisit la banque et saisit
   les champs que demande son module (identifiant, code secret…). Si la banque demande une
   **validation sur le téléphone** (authentification forte), le portail l'affiche et attend
   que vous validiez dans l'application de la banque ; si elle envoie un **code** (SMS…),
   il affiche un champ pour le saisir.
2. **Choisir les comptes** : woob liste les comptes de la connexion avec leur solde ; on
   coche ceux à suivre. Une même banque peut avoir plusieurs connexions (compte personnel,
   compte joint, compte professionnel).
3. **Synchroniser chaque jour** : avec Docker, la variable `SYNC_INTERVAL` (`86400` = une
   fois par jour) ; sinon une tâche planifiée, dont le portail donne la commande toute prête.
   On peut aussi synchroniser à la demande, depuis le portail ou les
   [applications mobiles](applications-mobiles.md).

À chaque synchronisation, Carbure **nettoie les libellés** (« FACTURE CARTE DU 040126 »
devient « CB »), **écarte les doublons**, rattache un salaire reçu en fin de mois au mois
qu'il finance, puis **catégorise** les nouvelles opérations avec vos règles. Il peut ensuite
vous envoyer une notification : synchronisation terminée, grosse dépense, budget atteint.
Le détail est dans [Fonctionnalités](fonctionnalites.md#comptes-bancaires-et-synchronisation).

## Vos identifiants restent chez vous

- Les identifiants bancaires sont confiés à **woob**, qui les garde dans son propre fichier
  sur **votre** serveur, lisible par lui seul. Carbure ne les enregistre pas dans sa base et
  ne les écrit jamais dans les logs.
- Aucun service tiers ne voit vos comptes : ni agrégateur, ni éditeur. Le projet Carbure
  n'a accès ni à vos identifiants ni à vos transactions.
- Supprimer une connexion fait oublier ses identifiants à woob.

Voir [Sécurité](securite.md) pour le détail.

## Et avec Firefly III ou Actual Budget ?

Ces outils open source passent par des **agrégateurs** (Enable Banking, SimpleFIN,
GoCardless…) pour se connecter aux banques : un service tiers, souvent avec un compte à
créer et parfois un abonnement. Carbure, comme Kresus, se connecte **directement** avec
woob, ce qui convient particulièrement aux banques françaises. Voir le
[comparatif](comparatif.md).

## Essayer

- La [démo en ligne](https://demo.carbure.org/portal/), avec des données fictives.
- L'[installation avec Docker](installation.md), sur un [NAS Synology](synology.md) ou
  avec [YunoHost](yunohost.md) : l'image inclut woob.
