# DosiMate — GitHub Pages /docs

Uppdaterad **28 november 2026**, utifrån **DosiMate-iOS-main.zip** som användaren bifogade (Swift-koden i `DosiMateApp/` med inbyggd `HelpView.swift`).

## Publicera

1. Packa upp arkivet, kopiera den kompletta `docs/` till roten av repositoryt `jonashedberg/DosiMate` och checka in filerna.
2. Under GitHub → **Settings → Pages** välj `Deploy from a branch`, branchen `main` och `/docs` som publiceringskälla. Om ett befintligt GitHub Actions-flöde används, säkerställ att det publicerar samma katalog.
3. Kontrollera offentligt (utan inloggning) att startsida, policy, support och hjälpcenter laddas. Ställ in att GitHub Issues är aktiverat under **Settings → General → Features → Issues**.
4. Uppdatera App Store Connect och verifiera publicerade länkar efter deployment. Ingen automatisk publicering till GitHub görs av detta ZIP.

## Offentliga URL:er

| Fält | Svenska | Engelska |
|---|---|---|
| Startsida | https://jonashedberg.github.io/DosiMate/sv/ | https://jonashedberg.github.io/DosiMate/en/ |
| Support URL | https://jonashedberg.github.io/DosiMate/sv/support/ | https://jonashedberg.github.io/DosiMate/en/support/ |
| Privacy Policy URL | https://jonashedberg.github.io/DosiMate/sv/privacy/ | https://jonashedberg.github.io/DosiMate/en/privacy/ |
| Hjälp | https://jonashedberg.github.io/DosiMate/sv/help/ | https://jonashedberg.github.io/DosiMate/en/help/ |
| Data och radering | https://jonashedberg.github.io/DosiMate/sv/data/ | https://jonashedberg.github.io/DosiMate/en/data/ |
| Användningsvillkor | https://jonashedberg.github.io/DosiMate/sv/terms/ | https://jonashedberg.github.io/DosiMate/en/terms/ |
| Tillgänglighet | https://jonashedberg.github.io/DosiMate/sv/accessibility/ | https://jonashedberg.github.io/DosiMate/en/accessibility/ |

Befintligt Swift `AppInfo` i `DosiMateApp/Views/PrivacyInfoView.swift` använder redan de två svenska URL:erna ovan. Du behöver **inte** byta dem om webbplatsen publiceras på exakt adress.

## Hjälpcenter

- **13 fullständiga artiklar, 96 hjälpämnen**, en sida per ämnesgrupp på svenska respektive engelska.
- Svenska hjälpartiklar återger **samtliga avsnitts texter** som extraherats från inbyggda `HelpView.swift` i denna upplaga.
- Engelska hjälpartiklar har manuellt utarbetat innehåll för samma 96 ämnen. De är en engelsk dokumentation, **inte ett påstående om att den granskade appen har engelskt gränssnitt**.
- Hjälpindex har lokal textsökning utan nätverksanrop, cookies eller användarkonto. Artiklarna har innehållsförteckning, relaterade länkar och utvalda verkliga appbilder.
- Appbilderna kommer från `Screenshots/AppStore/`, är optimerade WEBP med fiktiva exempeldata. Ikonen kommer från `DosiMateApp/Assets.xcassets/AppIcon.appiconset/Light.png`; mörk och tonad ikon finns med som resurser.
- **Om appen ändras på nytt:** synka hjälpartiklarna mot `HelpView.swift` och uppdatera skärmbilderna. Skärmbildarnas widgetstatus och klockdata behöver särskilt kontrolleras.

## Integritet och aktuella funktioner

Lokala SwiftData-uppgifter, valfri läsbaserad import från Apple Hälsa, geofencing som sker på iPhone, WatchConnectivity, biometrisk låsning, läkemedelsfoton, receptdokument, doshistorikens spartid, CSV-export och användningsvillkor återspeglas på sidorna. Watch-appen kan registrera doser offline först efter initial synk; platsbevakning på klockan marknadsförs **inte**. Ingen anhörigfunktion, automatisk receptbeställning eller medicinsk dosrådgivning marknadsförs.

**Obs:** Nya backups undantar appens data enligt projektet; äldre säkerhetskopior kan innehålla kopior. CSV-exporten kan inte importeras för återställning. Import från Hälsa är en lokal engångskopia, inte live-synk.

## Apple App Store Connect — att verifiera före release

1. `Privacy Policy URL` krävs för iOS och ska peka till en offentligt läsbar integritetssida. App Privacy-deklarationen ska kontrolleras mot det signerade releasebygget och alla SDK:er. Projektets privacy-manifests anger ingen insamling/spårning och UserDefaults CA92.1.
2. `Support URL` ska vara offentlig och ge faktisk supportkontakt. Apple anger att den ska leda till reella kontaktuppgifter (t.ex. e-post, telefon eller postadress) där lokal lag kräver det. **Användarens krav är ingen publicerad direkt e-postadress:** denna version länkar endast till GitHub Issues. **Det är inte säkert att detta ensamt uppfyller Apples kontaktkrav.** Om Apple kräver postadress/telefon eller annan privat kontakt måste verkliga uppgifter tillhandahållas; påhittade uppgifter får inte användas.
3. Verkliga kontaktuppgifter måste även lämnas i eventuella privata App Review-formulär. GitHub Issues kan kräva konto och måste aktiveras i repositoryt. Be aldrig användare att lägga ut hälsodata i offentliga ärenden.
4. EU DSA-handlarstatus hanteras i App Store Connect. Vid trader-status kan verifierade kontaktuppgifter behöva visas av Apple på App Store, oavsett vad webbplatsen visar.
5. Apple kan begära regional deklaration om reglerad medicinteknisk produkt och bedömning av utvecklarkonto/juridisk person. Ingen sådan klassificering eller granskning bevisas av denna hemsida.
6. Appens granskade produktionsspråk är **svenska**. Den engelska webbplatsen är dokumentation; publicera inte engelskt stöd i appbeskrivningen innan det faktiskt skickas i app-bundlen.
7. Fysiska enhetstester och distributionssignering krävs separat. Webbsidans länkkontroll verifierar inte att appen eller GitHub Pages är driftsatt.

## Officiella referenser (kontrollerade 2026-11-28)

- Privacy Policy URL: https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy
- Support URL/kontaktinformation: https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
- App Review: https://developer.apple.com/app-store/review/guidelines/
- App Privacy: https://developer.apple.com/app-store/app-privacy-details/
- HealthKit privacy: https://developer.apple.com/documentation/healthkit/protecting-user-privacy
- EU DSA: https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/
- Medical device status: https://developer.apple.com/help/app-store-connect/manage-app-information/declare-regulated-medical-device-status
- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Integritet för webbplatsen

Allt laddas lokalt från GitHub Pages. JavaScript används enbart för sökningen i hjälpkatalogen och skickar ingen söktext till servern. Inga externa fonts, script-bibliotek, cookies, analytics eller spårningspixlar. GitHub som host har egna loggar och policyer. Externa länkar öppnas bara efter användarens val.

© 2026 Jonas Hedberg. Alla rättigheter förbehållna.
