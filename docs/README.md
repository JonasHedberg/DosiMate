# RPN 116C — website

Website for **RPN 116C**, scientific (11C) and programmer (16C) RPN calculators for Apple Watch.

Live at **https://jonashedberg.github.io/RPN116C/**

| Page | URL |
|---|---|
| Home | `/` (`index.html`) |
| Help & user guide | `/help.html` |
| Support | `/support.html` |
| Privacy policy | `/privacy.html` |

## Publishing on GitHub Pages

1. Create a **public** repository named `RPN116C` under the `JonasHedberg` account.
2. Copy all files from this folder (including the hidden `.nojekyll` and `.github/` folder) to the root of the repository and push to `main`.
3. In the repository, go to **Settings → Pages**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.
4. Make sure **Issues** are enabled (**Settings → General → Features → Issues**). The issue forms in `.github/ISSUE_TEMPLATE/` power the Support page buttons.
5. Optional: create the labels `bug`, `question` and `enhancement` (GitHub creates them by default in new repositories).

The site is fully static: no build step, no cookies, no analytics and no third-party requests. Images are PNG. The screenshots in `assets/img/screens/` are real 422×514 captures from the Apple Watch Ultra 4 (49 mm) simulator.

## Structure

```
index.html, help.html, support.html, privacy.html, 404.html
assets/css/style.css     design system
assets/img/screens/      real Apple Watch simulator screenshots
assets/js/main.js        navigation, scroll reveal, gallery, RPN demo, TOC highlight
assets/img/              icons, favicon, App Store badge, social card (og-image.png)
.github/ISSUE_TEMPLATE/  bug report, question and feature request forms
```

The "Download on the App Store" badge is Apple's official artwork and must be used according to Apple's [marketing guidelines](https://developer.apple.com/app-store/marketing/guidelines/).

---

© 2026 Jonas Hedberg. All rights reserved. RPN 116C is not affiliated with or endorsed by HP Inc. HP, HP-11C and HP-16C are trademarks of their respective owners.
