# Tally

A black and white survivors-style game for phones, separate from Warm Word: https://psiloslubbin.github.io/Warm-Word/tally/

- `index.html` is the whole game. No build step.
- After any change, raise the number in both `sw.js` (`tally-v`) and `index.html` (`VER=`). Installed copies then update by themselves, never mid-run.
- Progress is in localStorage under `tally1`. Never rename it, and keep older saves loading.
- Design rules: black and white, with neon color only for the five shapes and what carries them. Loot tiers are tally marks, not colors.
- There is also a Claude artifact called Tally. It is the same game without the install parts (manifest, icons, service worker, version line) and with its font from Google Fonts.

Font: Azeret Mono (SIL Open Font License).
