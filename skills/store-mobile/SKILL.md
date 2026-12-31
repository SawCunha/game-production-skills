---
name: store-mobile
description: Conducts publishing a game on Google Play and on the App Store, from the account to the release button, with fees, mandatory tests, signing, privacy forms, age rating, page, review, gradual release and a schedule with the minimum deadlines. Use when the user mentions Google Play, Play Store, Play Console, App Store, TestFlight, Android or iPhone release, app bundle, provisioning, an app rejected in review, or how much it costs to publish on mobile. Not for designing for touch and short sessions (gd-mobile), selling inside the game (gd-economy) or configuring the build (partners unity-build-pipeline, unreal-packaging).
---

# Publishing on mobile

**Single goal:** reach the two mobile stores without discovering a mandatory step in the last week.

**Team:** `game-researcher` opens each rule on the official page on the day. Account, contract, bank, signing keys and the final click belong to the **user**. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

Checked on 2026-12-31. These stores change several times a year.

## What each one asks for

| | Google Play | App Store |
|---|---|---|
| Account | US$ 25, once | US$ 99 a year. If it is not renewed, the game leaves |
| Machine | Any | A Mac with the current Xcode, or a build service in the cloud |
| Share of sales | In Brazil, 15% up to US$ 1 million a year and 30% above it. Other countries have a newer split | 30%, or 15% in the program for small companies, which has to be requested |
| **What takes long** | **New personal account: closed test with at least 12 people for 14 days in a row**, and then a request. Company accounts do not go through it | Review of each version, usually in one or two days |
| File | App bundle (`.aab`), aimed at a recent Android: API 36 since August 2026 | Uploaded by Xcode or Transporter |
| Testing | Internal, closed and open tracks | TestFlight, up to 10 thousand outside testers |

**Start with one.** Android is cheaper and does not ask for a Mac. Which one your players use: `gd-mobile`.

## Minimum schedule, backwards

| When | What |
|---|---|
| 8 weeks | Accounts, with documents verified. Look for the 12 testers, and look for 20: some leave, and the count starts again |
| 5 weeks | Closed test on Google, TestFlight on Apple |
| 3 weeks | Request for production on Google, with answers about what the test taught |
| 2 weeks | Page, forms and rating complete in both |
| 1 week | Version for review. Choose **manual release** after approval |
| Day | Gradual release: 5%, 20%, 50%, 100%, looking at crashes at each step |

## Steps

1. **Fixed name:** the identifier (`com.studio.game`) never changes after publishing. Decide it with `gd-naming`.
2. **Signing keys.** On Google, use the store's key management and keep the upload key in two safe places outside git. The installer already protects `*.keystore`, `*.jks` and `*.p12`. Never ask for a password in the conversation.
3. **Version:** a number that rises at every upload (`versionCode`, build), besides the one the player sees.
4. **Privacy.** A page with the policy, and both forms saying what is collected, **including by each library** (ads, analytics, engine): `game-telemetry`. A game that may be played by children has its own program and stricter rules on ads.
5. **Age rating:** questionnaire in the store. Google uses IARC, which also gives the Brazilian rating. `game-business`, "Age rating".
6. **Page:** icon that works small, first two screenshots with the game being played, first line of the description. `game-marketing`, `gd-naming`.
7. **Purchases** go through the store's own system. In a paid or free game without purchases, skip it. Chance items: odds shown, and forbidden for minors in Brazil (`../gd-economy/references/monetization.md`).
8. **Test the file from the store**, and not the one from the cable, on a cheap phone and on an old one.
9. **Release** with `game-release`.

## If it is refused

Read the item of the rule they quote, reply in the same place with what changed, and ask when it is not clear. Usual reasons: it closes on opening, empty or test page, privacy form different from what the game does, a login without an account for the reviewer, name or icon that recalls another game, permission without a use.

## Check

- [ ] Installed from the store on two real devices
- [ ] Opens without a network, with a call in the middle, and coming back after an hour
- [ ] Privacy forms match what the network monitor shows
- [ ] Keys in two places, and somebody else knows where
- [ ] Contact e-mail that someone reads

## Pitfalls

- **Buying testers.** The store asks what they found. Use the community and friends, and take the opportunity to learn.
- **Launching at 100%** on a Friday.
- **Leaving Apple's membership to expire.**

## Next

`game-release`, `game-telemetry` for crashes, `game-improve`.

Sources: Play Console Help on testing for new personal accounts (official); fees, API and review time from several articles of October to December 2026 that quote the pages of Google and Apple (secondary). Weeks and percentages of the gradual release are working rules.
