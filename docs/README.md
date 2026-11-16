# DosiMate — GitHub Pages (`docs/`)

Denna mapp är en färdig statisk webbplats på **svenska och engelska**. Den använder DosiMates originalikon och exempelbild från Swift-projektet. Ingen backend, ingen extern typsnittsladdning, inga formulär, ingen analys och inga egna cookies. Ingen direkt e-postadress publiceras.

## Publicera

1. Lägg **hela mappen `docs`** i roten av GitHub-repositoryt med namnet **DosiMate** (exakt stavning, så att URL:erna nedan stämmer). Lägg alltså inte innehållet i en extra undermapp och ersätt inte projektets befintliga `Docs/` med stort D.
2. GitHub → **DosiMate → Settings → Pages** → under **Build and deployment** välj **Deploy from a branch** → välj din huvudbranch (vanligen `main`) och **`/docs`** → **Save**.
3. Kontrollera att den publika adressen är `https://GITHUB-ÄGARE.github.io/DosiMate/` och att sidorna nedan öppnas med HTTPS, även i privat webbläsarfönster.
4. Gå till **Settings → General → Features** och säkerställ att **Issues** är aktiverat. Repositoryt och Issues måste kunna nås av användarna. Skapa och kontrollera ett testärende. GitHub Issues kräver GitHub-konto av den som rapporterar.
5. Länkarna till GitHub Issues i webbplatsen härleder automatiskt ägarens GitHub-användarnamn från `GITHUB-ÄGARE.github.io`. Det går alltså utan att skriva in en ägare i koden när vanlig GitHub Pages-URL används. **Vid egen domän:** fyll i `configuredOwner` i `docs/assets/site.js` och verifiera länkarna. För lokal förhandsvisning går länkarna till GitHubs söksida som reserv.
6. Fyll i de exakta URL:erna i App Store Connect och i `DosiMateApp/Views/PrivacyInfoView.swift` enligt nedan. Bekräfta att webbsidorna inte är 404 och att alla supportlänkar fungerar före inskickning.

## Adresser för App Store Connect

Byt ut `GITHUB-ÄGARE` mot ditt verkliga GitHub-användarnamn eller organisationsnamn. Länkarna nedan är mallar; **använd aldrig mallarna oförändrade i App Store Connect**.

| Apple-fält | Svenska (`sv-SE`) | Engelska (`en-US`) | Status |
| --- | --- | --- | --- |
| **Support URL** | `https://GITHUB-ÄGARE.github.io/DosiMate/sv/support/` | `https://GITHUB-ÄGARE.github.io/DosiMate/en/support/` | Obligatorisk |
| **Privacy Policy URL** | `https://GITHUB-ÄGARE.github.io/DosiMate/sv/privacy/` | `https://GITHUB-ÄGARE.github.io/DosiMate/en/privacy/` | Obligatorisk |
| Privacy Choices URL | `https://GITHUB-ÄGARE.github.io/DosiMate/sv/data/` | `https://GITHUB-ÄGARE.github.io/DosiMate/en/data/` | Frivillig |
| Marketing URL | `https://GITHUB-ÄGARE.github.io/DosiMate/sv/` | `https://GITHUB-ÄGARE.github.io/DosiMate/en/` | Frivillig |
| Accessibility URL | `https://GITHUB-ÄGARE.github.io/DosiMate/sv/accessibility/` | `https://GITHUB-ÄGARE.github.io/DosiMate/en/accessibility/` | Frivillig |
| Copyright | `2026 Jonas Hedberg` | `2026 Jonas Hedberg` | Obligatorisk, Apple lägger själv till © |

**Lokalisering:** De två webbplatsspråken betyder inte att appen redan har engelskt gränssnitt. Projektets granskade releasekonfiguration har **svenska som enda produktionsspråk**. Publicera inte engelska appmetadata förrän appens engelska lokalisering verkligen är färdig och verifierad. Den engelska policyn och supportsidan kan ändå användas via språkväljaren.

## Swift-appens länkfält (måste ändras före inskickning)

I `DosiMateApp/Views/PrivacyInfoView.swift`, ersätt de två `nil`-värdena med verkliga publicerade adresser. Låt `contactEmail` vara `nil` om du inte vill ha en direkt e-postlänk i appen:

```swift
static let privacyPolicyURL: URL? = URL(string: "https://GITHUB-ÄGARE.github.io/DosiMate/sv/privacy/")
static let supportURL: URL? = URL(string: "https://GITHUB-ÄGARE.github.io/DosiMate/sv/support/")
static let contactEmail: String? = nil
```

**VIKTIGT:** Samma policy-URL ska vara lätt tillgänglig inuti appen enligt App Review Guidelines 5.1.1. Den här appen har en `PrivacyInfoView` under `Mer → Integritet och datahantering`, men den externa länken visas inte förrän `privacyPolicyURL` fylls i.

## Apples krav som inte kan uppfyllas enbart med denna webbplats

- **Verkliga kontaktuppgifter:** Apple anger att Support URL ska leda till verkliga kontaktuppgifter (postadress, telefon eller e-post där lokala regler kräver det) och guideline 1.5 kräver enkel kontakt. Här finns GitHub Issues utan direkt e-postadress, enligt önskemål. Det är en praktisk offentlig supportkanal, men **Apple kan bedöma att enbart Issues är otillräckligt**. Om App Review begär juridisk adress eller telefonnummer måste rätt uppgift läggas till; hitta inte på något. Om Issues stängs av är supportlänken inte en fungerande kontaktväg. Apple kan även kräva en separat alternativ kanal för privat support.
- **DSA (EU):** Fyll i korrekt handlarstatus i App Store Connect. Om Jonas Hedberg är näringsidkare enligt DSA måste Apple få verifierad adress, telefon och e-post som **Apple visar på App Store**, även om den här webbplatsen saknar e-post. Webbplatsen kringgår inte kravet.
- **App Review-kontakt:** Apple kan kräva verklig e-post/telefon till **granskningsteamet** i privata App Review-fält även när inga kontaktuppgifter publiceras på webben.
- **Reglerad medicinteknisk produkt:** Eftersom appen tillhör Medical/Health & Fitness eller hanterar medicinsk information kräver Apple bedömning av reglerad medicinteknisk produkt i berörda regioner (EU/EES, UK, USA). Behovet av registrering/produktgodkännande avgörs inte av en webbplats och får inte gissas. Om appen är en reglerad medicinteknisk produkt kan ytterligare uppgifter och en URL för bruksanvisning behövas.
- **Övrig appmetadata:** Åldersgräns, kategori, beskrivning, skärmbilder, pris, geografisk distribution, krypteringsfrågor, byggsignering och granskning hanteras i App Store Connect. Förslaget i projektet är `No, we do not collect data from this app`, givet det granskade bygget. Verifiera mot exakt releasebyggnad, nätverksanrop och alla SDK:er före publicering.
- **Produktkvalitet:** Detta paket verifierar inte att appen fungerar på verklig iPhone/Apple Watch eller är medicintekniskt godkänd. Webbplatsen kan inte avhjälpa kodfel i appen.

## Underlag från ZIP-projektet

- `AppStore/Metadata/sv-SE/privacy-policy.md`
- `AppStore/Metadata/sv-SE/support.md`
- `AppStore/Metadata/release-audit.md` (15 november 2026)
- `DosiMateApp/Views/PrivacyInfoView.swift`
- `DosiMateApp/PrivacyInfo.xcprivacy`, `DosiMateWatch/PrivacyInfo.xcprivacy`
- `DosiMateApp/Views/MoreAndHistory.swift`, `DosiMateApp/DosiMateApp.swift`
- `Screenshots/AppStore/iPhone/01-idag-oversikt.png`, `DosiMateApp/Assets.xcassets/AppIcon.appiconset/Light.png`

## Officiella källor (kontrollerade 16 november 2026)

- Apple, Support URL / Copyright: https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information
- Apple, App Privacy och Privacy Policy URL: https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy
- Apple, App Review Guidelines 1.5 och 5.1.1: https://developer.apple.com/app-store/review/guidelines/
- Apple, DSA-handlarstatus: https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/
- Apple, regulerade medicintekniska appar: https://developer.apple.com/help/app-store-connect/manage-app-information/declare-regulated-medical-device-status
- GitHub Pages, `/docs` på branch: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

© 2026 Jonas Hedberg. Alla rättigheter förbehållna.
