# Tally

A black and white survivors-style game for phones, separate from Warm Word: https://psiloslubbin.github.io/Warm-Word/tally/

- `index.html` is the whole game. No build step.
- After any change, raise the number in both `sw.js` (`tally-v`) and `index.html` (`VER=`). Installed copies then update by themselves, never mid-run.
- Progress is in localStorage under `tally1`. Never rename it, and keep older saves loading. By the owner's choice, every new `VER` resets ink, upgrades and found shapes (the old save is copied to `tally1-before`); the leaderboard and settings stay.
- Design rules: black and white, with in play, neon color only for the five shapes and what carries them. Classes and tree paths have their own border colors (`TINT`), on menu screens only. Loot tiers are tally marks, not colors.
- At level 30 the player picks the Sharpshooter (one potent shot, `line` in the code and in saved runs) or Max Aura (aura and area, `circle` in the code). Each later level is a point in that class's tree, all defined in `CLASSES`. A node opens when the one above it is full. Only 15 points per run (`POINTS`), then the usual three cards come back. The Laser is aimed by steering, never automatically.
- A run has 2 weapon slots and 3 bonus slots (`SLOTS`). `SKILLS` holds both; weapons are marked `w:1`. Lines always fills the first weapon slot. Bonuses should do something for every weapon.
- Plain to Special loot comes from shrines (`SHRINE`): stay in the circle; progress drains quickly once you leave. Only bosses still drop it directly.
- Weapon drops (`GEAR`) come in vanilla WoW tier colors (`TIER`). One per weapon, and a new one replaces the old. The color shows on the drop, its card and that weapon's number at the top, not on the attacks.
- Only bosses can be colored (`SUPER`). Two or more collected shapes combine into one body (`parts`); it looks bigger but is no easier to hit.
- Colored enemies take the shape they drop and have exactly one attack (`power`): red charges, blue sends a square shockwave, yellow fires five lines, green drains you while linked, violet opens a rift. The Reckoning (`RECK`) is a one-time super boss at level 55 with five lives, one per color.
- Zero (`ZERO`) is a one-time, colorless boss at level 100 with three lives. It alone drops Carry the One.
- From level 80 (`HARD_AT`) each level makes enemies tougher, faster, more numerous and harder-hitting (`HARD`).
- Animation speed (`save.anim`) is slow by default, for new players: time winds down before a choice opens (`G.hush`), choices arrive one by one, and time winds back up after (`G.wake`). Nothing can hurt you in between. Drops picked up meanwhile wait in `G.later`. Fast skips all of it.
- The leaderboard is the player's own ten longest runs, in `save.runs` on the device. A shared one (Firebase Realtime Database) is planned but not set up.
- Sounds are made in code (`SOUNDS`): soft taps, glass and breath on one five-note scale. Keep new ones quiet, round and in that scale. Saved as `snd`.
- There is also a Claude artifact called Tally. It is the same game without the install parts (manifest, icons, service worker, version line) and with its font from Google Fonts.

Font: Azeret Mono (SIL Open Font License).
