# DosiMate – GitHub Pages

Färdiga statiska webbfiler på svenska och engelska. Ingen byggprocess, serverkod, kakbanner, inloggning eller tredjeparts-JavaScript behövs. Copyright © 2026 Jonas Hedberg. Ingen direkt e-postadress publiceras.

## Publicera i rätt repository

1. Packa upp `DosiMate-docs.zip`. Kopiera hela mappen `docs` till roten i **JonasHedberg/DosiMate**. Behåll befintliga filer i repositoryn utanför den mappen.
2. Commit och push till den branch som ska publiceras, normalt `main`.
3. Öppna **Settings → Pages → Build and deployment → Deploy from a branch**. Välj rätt branch och **/docs**, därefter Save.
4. Vänta tills GitHubs Pages-jobb lyckats. Öppna adresserna nedan i ett privat webbläsarfönster. Kontrollera båda språk, bilder, mobilläge och GitHub-knappen för nytt ärende.
5. Behåll **Issues** aktiverat i repositoryn och bevaka inkommande ärenden. Kontrollera att en annan användare faktiskt kan skapa ett ärende.

Projektet där detta paket skapades har Git-remote `JonasHedberg/DosiMate-iOS`. Paketet är avsiktligt konfigurerat för **DosiMate** enligt beställningen. Inget har pushats eller publicerats av detta arbete. Byter du repository måste canonical-, sitemap-, 404- och supportadresser anpassas i generatorn.

## URL:er att fylla i App Store Connect efter publicering

| Fält | Svenska | Engelska |
| --- | --- | --- |
| Marketing URL (frivilligt) | https://jonashedberg.github.io/DosiMate/sv/ | https://jonashedberg.github.io/DosiMate/en/ |
| Support URL | https://jonashedberg.github.io/DosiMate/sv/support/ | https://jonashedberg.github.io/DosiMate/en/support/ |
| Privacy Policy URL | https://jonashedberg.github.io/DosiMate/sv/privacy/ | https://jonashedberg.github.io/DosiMate/en/privacy/ |
| Privacy Choices URL (frivilligt) | https://jonashedberg.github.io/DosiMate/sv/choices/ | https://jonashedberg.github.io/DosiMate/en/choices/ |
| Användningsvillkor | https://jonashedberg.github.io/DosiMate/sv/terms/ | https://jonashedberg.github.io/DosiMate/en/terms/ |
| Hjälp | https://jonashedberg.github.io/DosiMate/sv/help/ | https://jonashedberg.github.io/DosiMate/en/help/ |

Copyrightfält: **2026 Jonas Hedberg** (Apple lägger till copyrightsymbolen).

## Vad Apple kräver – kontrollerat 2026-11-29

Detta paket täcker webbplatsens innehåll. Det är ingen garanti för godkännande eller för att alla kontokrav och lokala lagkrav är uppfyllda.

| Krav | Leverans / kvarstående |
| --- | --- |
| Offentlig integritetspolicy | Båda språk finns. Beskriver uppgifter, ändamål, behörigheter, lagring, radering, tredjepart och kontakt. Publicera och verifiera URL. Policylänken måste även vara lätt åtkomlig i appen. |
| Support med faktisk kontaktinformation | Supportsidor och verklig länk till DosiMate Issues finns. **Inte fullt verifierat uppfyllt:** Apple beskriver verklig kontaktinformation, t.ex. juridisk adress, e-post eller telefon. Endast GitHub-ärenden kan därför inte förklaras tillräckligt. Ingen direkt e-post visas enligt beställningen. Utgivaren behöver lösa detta före inskickning, t.ex. med en verklig tillåten kontaktuppgift eller bekräftelse från Apple. Inga adress- eller telefonuppgifter har hittats på eller fabricerats. |
| App Privacy i App Store Connect | Måste fyllas i separat för hela releasebygget inklusive Watch och eventuella SDK:er. Nuvarande kod/manifest anger ingen spårning eller utvecklarinsamling. Lokalt behandlade hälsouppgifter är fortfarande känsliga. Kontrollera den exakta binären före svar. Webbplatsens GitHub-loggning och offentliga support beskrivs separat i policyn. |
| App Review-kontakt | Riktigt namn, fungerande e-post och telefon ska anges privat i App Store Connect. Webbplatsen ersätter inte dessa fält. |
| EU DSA | Fastställ verklig handlarstatus. Handlare behöver ge Apple adress, telefon och e-post som visas på produktsidan. En e-postfri webbplats undanröjer inte detta. Status kan inte väljas enbart för att undvika kontaktpublicering. |
| Licens och villkor | Appens användningsanvisningar finns på båda språk och Apples Standard EULA är länkad. Detta är inte en ny särskild EULA eller abonnemangspolicy; appen har inga sådana abonnemang i granskad kod. |
| Hälsa/medicinsk information | Texten ger inga dosråd eller påståenden om medicinska godkännanden. Utgivaren måste ändå avgöra medicinteknisk klassificering, rätt utvecklarkontotyp och regionala krav. Se särskilt 1.4 och 5.1.1(ix); en webbplats kan inte lösa dessa utgivarfrågor. |
| Övrig appinlämning | Åldersformulär, tillgänglighet, pris, avtal, export compliance, signerat releasebygge, verkliga enhetstester och korrekta App Store-bilder hanteras separat. Webbens hjälpbilder är inte utlovade som godkända App Store-format. |

### Primärkällor

- [Apple: Platform version information – Support URL, Marketing URL och App Review Information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/)
- [Apple: Manage app privacy – obligatorisk policy, valfri Privacy Choices, lokalisering och deklaration](https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy/)
- [Apple: App Review Guidelines – 1.4, 1.5, 5.1.1 och 5.1.3](https://developer.apple.com/app-store/review/guidelines/)
- [Apple: EU Digital Services Act trader requirements](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/)
- [GitHub: Privacy statement – värdtjänst och ärenden](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)
- [GitHub: Publicera från branch och /docs](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Hjälp och bilder

13 hjälpavsnitt per språk: kom igång, Idag, läkemedel, påminnelser, platser, mängd, recept, historik/export, Hälsa, Watch/widgetar, inställningar, symboler och felsökning. Alla artiklar finns som vanlig HTML även utan JavaScript. Sökning filtrerar lokalt i webbläsaren. Varje bild går att öppna i originalstorlek. Separat galleri visar samtliga 30 bilder.

16 nya faktiska simulatorbilder togs 2026-11-29 och kompletteras med 14 dokumenterade äldre simulatorbilder från appens hjälpassets. Inga bilder har skapats med AI. Läs [bildmanifestet](assets/screenshots/PROVENANCE.md) för enhet, datum och begränsningar. Bilderna visar fiktiva uppgifter och svenskt gränssnitt. Klockans synkvarning är en verklig demostatus, inte ett löfte om aktuell information. Engelska webbtexter förklarar också svenska bilder. Appens ofullständiga engelska lokalisering ändrades inte.

Nya bilder från Xcodes enhetsverktyg är 402×874 för telefon och 208×248 för klocka. Äldre iPhone-hjälpbilder har högre upplösning. Dessa är webbhjälpsbilder; ta separata native-resolution App Store-bilder för butikens bildfält.

## Underhåll

Webbplatsen kräver bara `docs`. I arbetsprojektet finns generator och redigerbart innehåll under `Website/`. Kör `python3 Website/build_site.py`, sedan `python3 Website/validate_site.py` efter ändringar. Vid appändringar: uppdatera båda språken, byt berörda simulatorbilder, ändra datum och granska policyn mot verklig implementation. Kör generatorn före ny paketering.

Statiska länkar, språkpar, bildreferenser och sitemap kontrollerades maskinellt. Simulatorbilder har granskats. Full visuell kontroll av webbplatsen i en riktig webbläsare återstår eftersom något webbläsarverktyg inte finns i denna miljö. Efter publicering måste live-adresser och ärendeflöde provas.
