# Tally

A black and white survivors-style game for phones, separate from Warm Word: https://psiloslubbin.github.io/Warm-Word/tally/

- `index.html` is the whole game. No build step.
- After any change, raise the number in both `sw.js` (`tally-v`) and `index.html` (`VER=`). Installed copies then update by themselves, never mid-run.
- Progress is in localStorage under `tally1`. Never rename it, and keep older saves loading.
- Design rules: black and white, with neon color only for the five shapes and what carries them. Loot tiers are tally marks, not colors.
- At level 30 the player picks The Line (one potent shot) or The Circle (aura and area). Each later level is a point in that class's tree, all defined in `CLASSES`. A node opens when the one above it is full. A full tree (30 points) goes back to the usual three cards.
- There is also a Claude artifact called Tally. It is the same game without the install parts (manifest, icons, service worker, version line) and with its font from Google Fonts.

Font: Azeret Mono (SIL Open Font License).
