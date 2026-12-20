---
title: "iPhone and Android mobile apps"
description: "The Carbure apps for iPhone and Android: connecting to your server, Face ID, transactions, budgets, trends and push notifications."
icon: material/cellphone
---

# Mobile apps

Carbure is available as a **native app** for **iPhone** (SwiftUI) and for **Android**
(Jetpack Compose). Both offer the same screens and connect to **your** Carbure server,
through the same [API](api.md) as the web portal: no data goes through a third-party
service, except push notifications, which are off by default (see
[below](#notifications-push)).

[![Play the video “Carbure on iPhone and Android: your budget in your pocket” (YouTube)](assets/mobile-apps-youtube.jpg){ width="1280" height="720" loading=lazy }<span class="teaser__play" aria-hidden="true"></span>](https://www.youtube.com/watch?v=YqSUd7L9fPg){ .teaser data-youtube="YqSUd7L9fPg" title="Carbure on iPhone and Android: your budget in your pocket (YouTube)" }

![Transactions of the month in the iPhone app](assets/mobile/ios-transactions.png){ loading=lazy }
![Budgets of the month in the Android app](assets/mobile/android-budgets.png){ loading=lazy }
![Trends over 24 months in the iPhone app](assets/mobile/ios-tendances.png){ loading=lazy }
{ .mobile-screens }

The apps are made for **day-to-day tracking**: viewing, checking, categorizing, adjusting
a budget, starting a sync. Administration (bank accounts, rules, categories, insights,
users, settings) and statement import remain in the [web portal](portail.md).

| | iPhone | Android |
|---|---|---|
| Minimum system | iOS 26 | Android 12 |
| Languages | French, English, German, Spanish, Italian, Portuguese (the phone's language) | French, English, German, Spanish, Italian, Portuguese (the phone's language) |
| Passwordless login | Face ID / Touch ID | fingerprint or face (strong biometrics) |
| Push notifications | Apple (APNs) | Google (Firebase Cloud Messaging) |
| Siri shortcuts | yes ([see below](#raccourcis-siri)) | no |
| Theme | system, light or dark | system, light or dark |

## Download { #telecharger }

[App Store (iPhone)](https://apps.apple.com/fr/app/carbure/id6824057363){ .md-button .md-button--primary }
[Google Play (Android)](https://play.google.com/store/apps/details?id=org.carbure.app){ .md-button .md-button--primary }

- **Free**, no ads nor subscription; **no data collected** (see
  [Privacy](confidentialite.md)).
- Available **in France** for now.
- **Requirement**: a Carbure server [installed](installation.md) and reachable from the
  phone, or the [online demo](https://demo.carbure.org/portal/) to try it.
- The web portal [can also be installed as an app](portail.md#installer-le-portail-comme-une-application)
  on your phone.

A rating or a review on the stores helps the project a lot. For help, join the
[Discord](https://discord.gg/QsxYw4Rx9D); for a bug, open an
[issue on GitHub](https://github.com/carbure-org/Carbure/issues).

## Login { #connexion }

### First launch { #premier-lancement }

From version 1.15.0, an app installed for the first time asks for the **address of your
server** (`https://<server>/api/`), with a link to the [installation guide](installation.md)
for those who do not have one yet. **Try the demo** opens the app without saving a server.

**Test the connection** checks that the server answers, that it is Carbure, and that its
version suits the app (1.5.0 at least). If all is well, the address is saved and the login
screen shows. Otherwise the app says why: server unreachable, no Carbure server at this
address, version too old, invalid certificate, etc.

!!! warning "`http` address"
    The app warns when the address starts with `http://`: passwords and banking data then
    travel in clear text. Use HTTPS as soon as the server can be reached from outside your
    local network.

This step no longer appears once a server is saved. The same warning and the same test are in
the server settings of the login screen (⚙) and in the [settings](#reglages) of the app.

### Login screen { #ecran-de-connexion }

The login screen asks for the **username** and **password** of the Carbure account.

![Login screen of the iPhone app, with the Try the demo button](assets/mobile/ios-connexion.png){ loading=lazy }
![Login screen of the Android app](assets/mobile/android-connexion.png){ loading=lazy }
{ .mobile-screens }

- **Server address**: the ⚙ button at the top right shows the API address field
  (`https://<server>/api/`); it must use `http` or `https`, with no username or password
  in the URL. It is saved at login, along with the last username entered.
- **Try the demo**: logs in to the [demo server](https://demo.carbure.org/portal/) with a shared
  account, without touching the saved server or password. A **DEMO** badge appears under
  the month.
- **Server version**: before each login, the app reads `GET /health`; if the server
  requires a more recent version of the app (`min_mobile_version`), login is refused with
  a message asking you to update the app.
- **Error messages**: wrong credentials, locked account (after 5 failures, see
  [Security](securite.md)), server not found or unreachable.
- **Registered device**: at login, the app sends the phone's name and platform and its
  notification token; the device appears in **My profile → My devices** in the portal,
  where it can be deleted.
- **Session**: the session token stays in memory; you have to log in again (with your
  password or biometrics) each time the app is launched.

### Two-factor authentication { #double-authentification }

When [two-factor authentication](securite.md#double-authentification-totp) is required, a
second screen asks for the **6-digit code** from the authenticator app, or a **recovery
code** (`xxxxx-xxxxx`). If the user does not have an authenticator app yet, the app shows
the key to add, with the **Add to an authenticator app** (`otpauth://` link) and **Copy
the key** buttons, then, once the first code is accepted, the **10 recovery codes** to
copy and keep before opening the session. The code is no longer requested afterwards from
that phone.

### Face ID and fingerprint { #face-id-et-empreinte }

In **Settings → Security**, **biometric login** (Face ID or Touch ID on iPhone, fingerprint
or face on Android) saves the username and password at the next login:

- on iPhone, in the **Keychain**, limited to this device;
- on Android, encrypted with a **Keystore** key that requires biometrics on every use; a
  new face or fingerprint enrolled on the phone erases them.

The login screen then offers biometrics automatically. The password is only sent to the
server for which it was entered; disabling the option, changing server or a rejected
password erases it. Logging out keeps it.

### Login link { #lien-de-connexion }

A `https://carbure.org/app/?server=<API URL>&user=<username>` link, opened on
the phone (or scanned as a QR code with the camera), opens the app and pre-fills the
server and the username, after confirmation: the app warns that the password will be sent
to this server and that the current session will be closed.

The portal shows this QR code in **My profile → My devices** (**Connect the mobile
app**): it holds the address of the API, the one of the `public_url` setting when it is
set (otherwise the address the portal is opened with), with no username nor password. A
`localhost` or `127.0.0.1` address, which a phone cannot reach, is flagged.

## Loading { #chargement }

After login, the app loads the current month (categories, budgets, transactions,
insights), showing each step; if it fails, **Retry** restarts the loading.

## Main screen { #ecran-principal }

- **Header**: the menu (☰), the displayed **month** with its previous / next arrows, and
  a switch that **hides checked transactions** (in all lists and the counter) to keep only
  those to review.
- **Tab bar**: **Transactions** (with their count), **Budget** and **Insights**. Changing
  the month reloads all three.
- **Tablet**: on an Android tablet, the content is centered on the screen.
- **Read-only member**: they see the same screens, but the app offers them no change
  (check-off, category, budget, synchronization), which the server would refuse anyway
  (see [The household](fonctionnalites.md#le-foyer)).

### Transactions { #transactions }

The list of the month's transactions: category icon and color, a check mark if the
transaction is checked, label, date and amount (green for a credit, red for an expense
over 100 €).

As in the portal, a **Monthly** badge follows the date of the **recurring** transactions of
the month (salary, rent, subscriptions, bills), found by the server about once a month
around the same day (see [`GET /transaction/recurring`](api.md#get-transactionrecurring)).

From version 1.15.0, a bar above the list tells how many transactions are recurring this
month, received and expected (missing, in a past month). **Only these** shows only the
recurring transactions received, then those **expected**, with their usual day and amount
(after `≈`, the average, when it varies). With a server older than October 2026, the
transactions show without badge nor bar.

![Transactions of the month in the Android app](assets/mobile/android-transactions.png){ loading=lazy }
{ .mobile-screens }

A transaction opens its **details** (category, amount, label, date, card) with two
actions:

- **Categorize**: choose the category in the tree (a parent category opens its
  subcategories); the transaction is also checked.
- **Point**: marks the transaction as checked.

As in the portal, these actions are shared by the household (see
[Features](fonctionnalites.md#transactions)).

### Budget { #budget }

The categories of the month, those with a budget first: amount spent and, if there is a
budget, a progress bar with the percentage. The amount carries its sign: `-€350` for an
expense, `+€20` for an income or when the refunds of the month exceed the expenses.

The color of the bar, the percentage and the amount says whether the budget holds:
**green** within the budget, **orange** over by 5 % of the budget at most, **red** beyond.
Without a budget, the amount keeps the color of the category. The ring of the details
follows the same rule.

A category opens its **details**: a **ring** showing the budget used, then its
**sub-budgets** (if it has subcategories) or its **transactions** of the month. The ⚙
button **changes the budget** of that month, in whole amounts, as in the portal:

- **Category with subcategories**: the **sum of the sub-categories** or a **set amount**.
  A budget that is a sum is marked `Σ`.
- **Category without subcategories**: an amount, or **no budget**.
- **Note** (Carbure 1.13 or later): a reminder of what the budget covers, shown in the
  details.

Transactions put directly on a category that has subcategories are listed with its
sub-budgets, as **"Food (no sub-category)"** (Carbure 1.13 or later).

When the displayed month has no budget and the previous one has some, a button above the
list **copies the budgets of the previous month**: fill in only, or overwrite. A read-only
member sees neither this button nor the ⚙.

![Budgets of the month in the iPhone app](assets/mobile/ios-budgets.png){ loading=lazy }
{ .mobile-screens }

### Insights { #apercus }

The month's [insights](insights.md) shown on the server (expenses, income, remaining,
savings…), as tiles, and a **square chart** of the month: each square is worth 100 €
(the scale adapts), with what was spent in red, the remaining planned budget in blue and
the rest of the income in green.

![Insights of the month in the iPhone app](assets/mobile/ios-apercus.png){ loading=lazy }
![Insights of the month in the Android app](assets/mobile/android-apercus.png){ loading=lazy }
{ .mobile-screens }

## Menu { #menu }

### My profile { #mon-profil }

At the top of the menu, **your name** opens **My profile**, as in the
[portal](portail.md#mon-profil): your name and address, then four sections.

- **Profile**: first name, last name, email, language (of the portal, the notifications and
  the emails) and password (leave blank to keep it; 8 characters minimum). Changing the
  email or the password asks for the **current password**; the username cannot be
  changed. A new password closes the other sessions, but not the app's, and the
  [biometric login](#face-id-et-empreinte) takes the new password. The **appearance**
  (System, Light, Dark) is also set here.
- **Two-factor authentication**: on or off, and the number of recovery codes left. **Set up
  an app** shows the key to copy, or to open directly in the authenticator app, then asks
  for its first code; the **recovery codes** are then shown once. Once on: **New recovery
  codes** and **Disable**, with a code of the app (or a recovery code to disable).
- **Notifications**: for each kind (synchronization, "Notify" rule, large expense, budget
  exceeded, insight alert, scam, balance), **push** and **email**, saved at each change.
  The thresholds are set here too: the amount of a **large expense** (empty: disabled), the
  alert percentage of **all the budgets** and the one of chosen **categories** (from 50 to
  200 %). A channel the server cannot use (no push service, no SMTP server, no email
  address) is greyed out, with the reason.
- **My devices**: the **mobile apps** (system, app version, last use, and a warning when
  the app sent no notification token) and the **web browsers** signed in to the portal.
  Each is removed after a confirmation, except the phone in use; removing a browser does
  not close its session.

On an older server, the sections it does not know yet (two-factor authentication,
notifications, browsers) do not show.

### Trends { #tendances }

The **last 24 months**: income above the axis, expenses below and the balance curve (blue
when the month allowed you to put money aside, orange when it went over).

- Tapping or dragging on the chart shows the balance of a month.
- The legend hides or shows each series.
- Below the chart: the change in expenses (recent half of the period compared with the
  older one), average expenses and income, the cumulative balance, the number of months
  over budget, and the months with the highest and lowest expenses.

![Trends over 24 months in the Android app](assets/mobile/android-tendances.png){ loading=lazy }
{ .mobile-screens }

### Sync { #synchronisation }

Starts the [bank sync](fonctionnalites.md#deroulement-dune-synchronisation) of all
accounts and shows its **live log**, colored by level (info, success, warning, error).
Leaving the screen interrupts it.

!!! warning "Approval by the bank"
    When the bank asks for approval (code, SMS), the app shows it in the log but does not
    let you respond: approve it from the [portal](portail.md#authentification-forte-2fa).

### Settings { #reglages }

- **Server**: the server address; changing it logs you out and forgets the saved
  password. **Test the connection** checks the typed address without saving it.
  **Reset to Default** restores the default address.
- **Appearance**: **System**, **Light** or **Dark**, applied immediately and saved in the
  profile: the same theme is used in the portal and on the other devices.
- **Security**: [biometric login](#face-id-et-empreinte).
- **Notifications**: **Test Push Notification** sends a test notification to each device
  of the account and shows the result.

![Budgets in dark theme in the iPhone app](assets/mobile/ios-mode-sombre.png){ loading=lazy }
![Budgets in dark theme in the Android app](assets/mobile/android-mode-sombre.png){ loading=lazy }
{ .mobile-screens }

**Share Carbure**, in the menu, sends the app's link to your contacts through the phone's
share sheet. **About** shows the app version; **Logout** closes the session after confirmation.

## Siri shortcuts (iPhone) { #raccourcis-siri }

The iPhone app offers six **shortcuts**, ready to use with no setup: just say the phrase
to Siri. They also show in the **Shortcuts** app and in Spotlight search, and can be
assigned to the Action button.

| Shortcut | Siri phrases | What opens |
|---|---|---|
| **Budgets** | "Show my budgets in Carbure", "Open my Carbure budgets" | the [Budget](#budget) tab |
| **Transactions to Point** | "Show my transactions to point in Carbure", "What do I have to point in Carbure" | the [Transactions](#transactions) tab, checked transactions hidden |
| **Transactions** | "Show my transactions in Carbure", "Open my Carbure transactions" | the [Transactions](#transactions) tab |
| **Insights** | "Show my insights in Carbure", "Show my month in Carbure" | the [Insights](#apercus) tab |
| **Trends** | "Show my trends in Carbure", "Show my spending history in Carbure" | the [Trends](#tendances) screen |
| **Bank Sync** | "Sync my bank accounts with Carbure", "Start a bank sync in Carbure" | the [Sync](#synchronisation) screen, which **starts the synchronization** |

- The phrases follow the phone's language (in French: « Affiche mes budgets dans Carbure »…).
- The app always opens in the foreground: when no session is open, the login screen
  (Face ID) comes first, then the requested screen shows.
- In the **Shortcuts** app, the **Open a Screen** action lets you pick the screen and use
  it in your own shortcuts or automations.
- A **read-only** member cannot synchronize: the shortcut then opens the menu without
  starting a sync.

## Push notifications { #notifications-push }

On first launch, the app asks for permission to show notifications (on Android from
version 13). It then receives the server's notifications, including when it is open:

- sync result of each account;
- large expense, above the user's threshold;
- transaction matching a "Send a notification" rule;
- monthly budget reached.

The content, recipients, language and choice of channels (push, email) are described in
[Features](fonctionnalites.md#notifications); they are set in **My profile →
Notifications**, in the app as in the portal. On iPhone, the app **badge** shows the number of
transactions to review.

Notifications go through the **Carbure Push** relay, which the administrator enables for
the instance (see [Configuration](configuration.md#push)), then through Apple (APNs) or
Google (Firebase Cloud Messaging). Without this registration, the apps work but do not
receive push notifications.

## Privacy { #confidentialite }

The apps only connect to the server you specify (and to the demo server if you try it),
with no ads or audience measurement. Bank data stays in memory and disappears when the
app is closed; only the server address, the last username, the theme and, if you enable
it, the password protected by biometrics are kept on the phone. Details:
[Privacy policy](confidentialite.md).

## Limitations { #limites }

- No **offline mode**: the server must be reachable.
- No **search** or editing of transactions beyond checking and category; a checked
  transaction cannot be set back to "not checked".
- No **deletion** of budgets, and no administration (accounts, rules, categories,
  insights, users): these screens are in the portal.
- **Split, manual entry and tags**: they are done in the portal. The apps show the **parts**
  of a split transaction as transactions of their own (same label, each in its category,
  the total staying the bank's one) and the transactions entered by hand like the others;
  they do not show the tags yet.
- Amounts in **euros**, like the server.
