# Screenshot provenance / Bildkällor

Copyright © 2026 Jonas Hedberg. All images show the real DosiMate app running in Apple Simulator. No generated UI, translated overlays, composites, or upscaling are used.

## New captures, 29 November 2026

Captured through Xcode's DeviceInteractionSynthesize, using the existing dedicated **Help Screenshots** iPhone 17 simulator (iOS 27.2) and Apple Watch Series 12 46 mm simulator (watchOS 27.2). Xcode exports these captures at 402 × 874 and 208 × 248 pixels respectively; these are help illustrations, not full-resolution App Store submission files.

The app ran with its DEBUG `--screenshot-data` option and fictional demonstration records. Existing demo data was preserved; no reset or deletion was performed. No dose was registered during this capture session. Both device sessions were closed after capture.

| File | Device | Screen |
| --- | --- | --- |
| today-sv.png | iPhone 17 | Today, next unacknowledged dose, quick registration and daily status |
| medicines-sv.png | iPhone 17 | Medicine list, strengths, shapes and available amounts |
| medicine-detail-sv.png | iPhone 17 | Medicine identity, locked fields after recorded doses, saved dose information |
| reminders-sv.png | iPhone 17 | Reminder list, linked location and relative reminder |
| prescriptions-sv.png | iPhone 17 | Active prescriptions |
| more-sv.png | iPhone 17 | History, inventory, places, settings, privacy and help navigation |
| settings-sv.png | iPhone 17 | Appearance, history retention and archive settings |
| places-sv.png | iPhone 17 | Named place, radius, weekdays and activation switch |
| place-editor-sv.png | iPhone 17 | Place name, address, actual Apple map and weekdays |
| place-weekdays-sv.png | iPhone 17 | All seven weekday switches and monitoring radius |
| watch-overview-sv.png | Watch Series 12 | Quick intake, unscheduled history, last sync and stale schedule warning |
| watch-choose-medicine-sv.png | Watch Series 12 | Select medicine for an unscheduled intake |
| watch-quick-intake-sv.png | Watch Series 12 | Medicine and amount controls |
| watch-intake-confirmation-sv.png | Watch Series 12 | Medical caution and Register button, before registering |
| watch-history-sv.png | Watch Series 12 | Previously recorded unscheduled intakes with names, amounts and timestamps |
| watch-scheduled-dose-sv.png | Watch Series 12 | Overdue scheduled dose with Taken and Skip controls |

All captured interfaces are **Swedish**. Launching the iPhone app with English language/US locale arguments changed formatting but did not translate its hard-coded Swedish interface. The website's English guide must therefore explicitly identify figures as Swedish UI, with English explanations. English app localization is outside this website task.

Visible scroll boundaries and blurred content behind system navigation bars are normal system rendering. Watch navigation titles can be truncated by watchOS. The Watch overview deliberately exposes the existing last-sync timestamp and warning: it must not be presented as proof of current real-device synchronization. The watch quick-intake screenshot is a natural scroll excerpt: scroll further to read the caution and Register button shown in the separate confirmation image.

## Existing real captures used as supplements

`Help*.png` are copied without modification from `DosiMateApp/Assets.xcassets/Help*.imageset/`. Their original provenance is recorded in `Documentation/help-screenshots.md`: iPhone 17 simulator, Swedish, light appearance, 19 November 2026, fictional `--screenshot-data` records. They show additional steps such as first-launch terms, Health import, prescription documents, medicine photos, stock, history and reminder editing.

These historical images can differ slightly from the current interface. Prefer the new captures above when both cover the same screen. Captures are documentation only; simulator use does not validate real-device notification delivery, location transitions, background behavior or Watch transfer reliability.
