---
title: "Alternative à Linxo et Bankin', gratuite et sans pub"
description: "Carbure, alternative open source à Linxo et Bankin' : banques françaises, budgets, apps mobiles. Gratuit, sans publicité, vos données chez vous."
icon: material/swap-horizontal
---

# Alternative à Linxo et Bankin'

Linxo et Bankin' sont les applications de budget les plus connues en France : elles
regroupent vos comptes bancaires, catégorisent vos dépenses et suivent vos budgets.
**Carbure** fait la même chose, avec trois différences : il est **gratuit sans
restriction**, **sans publicité**, et vos données restent **sur votre propre serveur**.

## En bref

| | **Carbure** | **Linxo** | **Bankin'** |
|---|---|---|---|
| Prix | Gratuit, toutes fonctionnalités | Gratuit avec publicité ; Premium payant | Gratuit avec publicité ; Bankin' Plus et Pro payants |
| Publicité | ➖ aucune | ✅ dans la version gratuite | ✅ dans la version gratuite |
| Où sont vos données | Sur **votre** serveur, NAS ou mini-PC | Chez l'éditeur | Chez l'éditeur |
| Connexion aux banques | Directe, depuis votre serveur, avec [woob](banques.md) | Agrégateur de l'éditeur (DSP2) | Agrégateur de l'éditeur (DSP2) |
| Code source | ✅ open source, licence MIT | ➖ | ➖ |
| Apps iPhone et Android | ✅ natives, gratuites | ✅ | ✅ |
| Budgets par catégorie, tendances | ✅ | ✅ | ✅ |
| Règles de catégorisation | ✅ vos mots-clés ou conditions (libellé, montant), proposées après un choix manuel | ⚠️ automatique, personnalisable | ⚠️ automatique, personnalisable |
| Foyer à plusieurs | ✅ comptes partagés, chacun son identifiant, profil lecture seule | ⚠️ | ⚠️ |
| Indicateurs sur mesure | ✅ [insights](insights.md) SQL | ➖ | ➖ |
| Agent IA (Claude, ChatGPT…) | ✅ [serveur MCP](mcp.md) intégré | ➖ | ➖ |
| Installation | À héberger soi-même (Docker, Synology, YunoHost) | Rien à installer | Rien à installer |

D'après les offres publiques de Linxo et Bankin' en décembre 2026 (Linxo Premium autour de
4 € par mois, Bankin' Plus autour de 40 € par an). Une erreur ? Signalez-la dans une
[issue](https://github.com/carbure-org/Carbure/issues).

## Pourquoi choisir Carbure

- **Gratuit pour de bon.** Pas d'offre premium, pas de fonctionnalité réservée, pas de
  publicité : Carbure est un logiciel libre. Le seul coût est la machine qui le fait
  tourner, souvent un NAS ou un mini-PC que vous avez déjà.
- **Vos données chez vous.** Vos transactions sont dans votre base de données, sur votre
  machine. Ni l'éditeur ni un agrégateur ne les voient : il n'y a personne pour les
  analyser, les revendre ou se les faire voler.
- **Les banques françaises.** woob, le logiciel libre que Carbure utilise, couvre les
  grandes banques françaises et les banques en ligne : voir les
  [banques prises en charge](banques.md). Pour les autres, l'import de relevés (OFX, QIF,
  CSV, CAMT.053) reconnaît les exports de nombreuses banques.
- **Pensé pour le foyer.** Comptes, catégories et budgets communs ; chacun a son
  identifiant, sa langue, ses alertes et son téléphone.
- **Plus loin que le suivi.** Flux du mois, tendances sur plusieurs années, indicateurs
  calculés par vos propres requêtes, et un agent IA qui répond à « combien ai-je dépensé en
  courses cette année ? » en lecture seule.

## Ce que Carbure ne fait pas (encore)

Soyons honnêtes, Linxo et Bankin' gardent des avantages :

- **Rien à installer** : Carbure s'héberge soi-même. Avec Docker ou sur un NAS Synology,
  comptez un quart d'heure ; la [démo en ligne](https://demo.carbure.org/portal/) permet d'essayer
  avant.
- **Une seule devise** par installation, pas d'**objectifs d'épargne**, pas d'échéancier
  de factures ni de prévision du solde.
- **Pas de virements** depuis l'application : Carbure suit vos comptes, en lecture seule.

La liste complète est dans les [limites connues](fonctionnalites.md#limites-connues).

## Passer de Linxo ou Bankin' à Carbure

1. **Installez Carbure** : [avec Docker](installation.md), sur un
   [NAS Synology](synology.md) ou avec [YunoHost](yunohost.md). Un assistant dans le
   navigateur termine l'installation.
2. **Connectez vos banques** depuis le portail : voir
   [Synchronisation des banques françaises](banques.md).
3. **Reprenez votre historique** : téléchargez les relevés des mois passés sur le site de
   votre banque (OFX de préférence) et importez-les ; les doublons avec les opérations déjà
   synchronisées sont signalés.
4. **Installez les apps** [iPhone et Android](applications-mobiles.md) et activez les
   notifications.

Une question ? La [FAQ](faq.md) et le [Discord](assistance.md) sont là pour ça.
