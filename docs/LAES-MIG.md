# DosiMate – webbplats

Denna zip innehåller en färdig webbplats. **`index.html` ligger i zip-filens rot** (öppna den direkt i webbläsaren för att prova lokalt – språk väljs automatiskt, svenska/engelska).

| Mapp/fil | Innehåll |
| --- | --- |
| `index.html` | Språkväljare/startsida (skickar vidare till `sv/` eller `en/`) |
| `sv/`, `en/` | Startsida, hjälp (13 artiklar), support, integritet, villkor, dina data |
| `assets/` | CSS, JS, bilder (skärmdumpar från simulatorn), ikon, delningsbilder |
| `404.html`, `sitemap.xml`, `robots.txt`, `.nojekyll` | Standardfiler för GitHub Pages |
| `source/` | Generator (`build_site.py`), texter, bilder och ärendemallar för GitHub |

## Publicera på GitHub Pages

1. Skapa mappen `docs/` i repot **JonasHedberg/DosiMate** och lägg **hela innehållet** i zip-filens rot dit (utom `source/` och denna fil, om du inte vill ha dem) – så att `docs/index.html` finns. Dolda filen `.nojekyll` ska följa med.
2. Kopiera `source/github-issue-templates/*` till `.github/ISSUE_TEMPLATE/` (valfritt, ger strukturerade ärenden).
3. Commit + push. Settings → Pages → Deploy from a branch → `main` / `/docs`.
4. Aktivera Issues i repot och öppna `https://jonashedberg.github.io/DosiMate/`.

(Ska sidan ligga i repots rot i stället för `docs/`: välj `/ (root)` och lägg innehållet i roten.)

## Uppdatera

Se `source/README.md`. Kör `python3 source/build_site.py` i ett projekt där mappen heter `Website/` (generatorn skriver till `docs/`).
