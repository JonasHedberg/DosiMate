# DosiMate – webbplats (GitHub Pages)

Tvåspråkig (svenska/engelska), helt statisk webbplats utan ramverk, kakor, analys eller externa anrop.

## Publicera

1. Kopiera mappen `docs/` till roten av repot **JonasHedberg/DosiMate** (behåll övrigt innehåll).
2. Kopiera filerna i `Website/github-issue-templates/` till `.github/ISSUE_TEMPLATE/` i samma repo (valfritt men rekommenderat – ger strukturerade ärenden).
3. Commit och push. Öppna **Settings → Pages → Deploy from a branch → main → /docs**.
4. Kontrollera att **Issues** är aktiverat i repot (Settings → Features).
5. Öppna `https://jonashedberg.github.io/DosiMate/` och testa båda språken samt "Skapa felrapport" i en privat flik.

## Sidor (per språk: `/sv/` och `/en/`)

| Sida | Sökväg |
| --- | --- |
| Startsida | `/` |
| Hjälp (13 artiklar, sök) | `/help/` |
| Support (GitHub Issues med förifyllda mallar) | `/support/` |
| Integritetspolicy | `/privacy/` |
| Dina data och val | `/choices/` |
| Användningsvillkor | `/terms/` |

URL:er för App Store Connect: Support `…/sv/support/`, Privacy `…/sv/privacy/`, Marketing `…/sv/` (motsvarande `en`).

## När appen finns i App Store

Sök efter `store_badge` i `build_site.py` och byt `<span class="store-badge">` mot en länk (`<a href="https://apps.apple.com/…">`) – och ta bort `cursor:not-allowed` i `site.css`. Uppdatera även `cta_soon` i `home_content.py`. Kör sedan bygget.

## Ändra innehåll

* Texter på startsidan och supportsidan: `home_content.py` (båda språken).
* Hjälpartiklar: `help-sv.json`, `help-en.json`. Juridiska texter: `policies.json`.
* Design: `site.css`. Bilder: `img/` (kopieras till `docs/assets`).
* `python3 Website/build_site.py` bygger om `docs/`, `python3 Website/validate_site.py` kontrollerar länkar, bilder och språkpar.

## Skärmdumpar

Alla bilder är riktiga skärmdumpar från appen i simulatorn (iPhone 18 Pro Max, iOS 27.2, och Apple Watch Series 12 46 mm) med fiktiva demodata, tagna på svenska och engelska. Widgetbilden visar de riktiga widgetarna (liten och medelstor) på hemskärmen, och klockbilderna visar klockappen samt DosiMate-widgeten i Smart Stack (watchOS 27). Klockbilderna är 416 × 496 px. Demodata väljer språk efter simulatorns språk (DEBUG-läge, `--screenshot-data`). Ta nya bilder vid större UI-ändringar och lägg dem i `img/` som `sv-<namn>.jpg` / `en-<namn>.jpg` (690 × 1500).

## Obs

* Webbplatsens integritetspolicy uppdaterades så att avsnittet om säkerhetskopior stämmer med appens egen text (databasen ingår i användarens iCloud-/datorsäkerhetskopia).
* Apple kräver verklig kontaktinformation för support/App Review; endast GitHub Issues räcker eventuellt inte. Se utgivarens checklista i `AppStore/Metadata/submission-checklist.md`.
