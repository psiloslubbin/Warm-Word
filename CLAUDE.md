# Warm Word: guide for Claude

A word guessing game about meaning. Static files on GitHub Pages, no build step for the game itself: https://psiloslubbin.github.io/Warm-Word/ (capital W's matter). The owner plays it from an iPhone Home Screen icon and isn't a programmer, so explain changes in plain words, without code.

## How we work

- When the owner asks for a change to the game, that is the go-ahead to test it and upload it. If they're only thinking out loud, discuss it and change nothing.
- Every change to a game file needs a new version number, the same in two places: `VER=` in `index.html` and `warmword-v` in `sw.js`. Phones only notice an update when `sw.js` changes.
- Run `tools/tests/run.sh`, look at screenshots of anything visual at phone size (360 to 390 wide), then `tools/upload.sh "What changed"`. Wait about 80 seconds and check the live `sw.js` shows the new number.
- Then tell the owner it's live: tap **Refresh** when "Update ready" appears, or **?** then **Check for updates**.
- Saved games live in the phone's localStorage under `warmword1`. Never rename that key, and make sure older saves still load. Never suggest deleting the Home Screen icon: it can erase points and streak. Changing the icon would need that, so leave it.
- The owner also has a copy of the game as a Claude artifact called Warm Word. To refresh it: run `python3 tools/claude_copy.py out.html` and publish that as `index.html`, with `words.json` if it changed.

## Files

- `index.html`: the whole game, with its styles and script
- `words.json`: built file, don't edit by hand. Guess words (commonest first), other word forms, secret words by level, names to capitalize, rude words to keep out of hints, and the packed word vectors
- `sw.js`: offline copy and updates
- `tools/words/`: the word lists and `build.py`
- `tools/tests/`: browser tests; `run.sh scoring hints` runs just some

## Changing words

Edit the lists in `tools/words/`, run `setup.sh` once (downloads about 400 MB) and then `build.py`. Put the new size of `words.json` in `SIZE=` in `index.html`, raise the version, test, upload.

- `guesses.txt`: every word the game accepts, lowercase, one per line
- `secret-1-easy.txt` to `secret-4-expert.txt`: words that can be the answer. **Add new ones at the end.** The daily word walks these lists in order, so reordering changes upcoming days
- `names.txt`: guesses shown with a capital (places, nationalities, months, brands). Guesses only, never secrets or hints unless the answer is a name
- `rude.txt`: accepted as guesses, but only shown in hints or closest-word lists for words someone set. Scrambled with rot13
- `blocked.txt`: never accepted: slurs, and words for sexual violence or child abuse. Whole words only. An earlier version matched parts of words and blocked "therapist" and "basement". Scrambled with rot13
- `topics.txt`: the topics in Endless, a `## Heading` and then secret words. Drafted by `topics_draft.py` from WordNet and checked by eye, so edit it by hand. A topic with fewer than 12 words at the chosen level fills in from the nearest levels
- `lookup.json`: words whose vector is stored under another spelling

Closeness is a blend, explained at the top of `build.py`. It prints a score against human ratings; don't ship a version that scores lower than about 0.78 on WordSim and 0.52 on SimLex. Known weak spots: words with several meanings get one blended position, and rare words have odd neighbors. Names with a space don't work.

The owner may paste a list that starts "Warm Word rankings that felt wrong". Those are flags from the game: look for patterns before changing single words.

## Rules of the game

- Rank 1 is the answer. Red 2 to 10, orange to 100, yellow to 1,000, green to 5,000, blue beyond.
- Each ring pays once, when one of your own guesses first reaches it: green 50, yellow 100, orange 200, red 300, bullseye 500. Passing a ring collects it.
- Speed bonus starts at 500, drops 10 per guess or hint, paid on solving.
- Level multiplies everything: Easy 1, Medium 1.5, Hard 2, Expert 3. Giving up keeps the rings won.
- Hints: up to 3, each a word 5 to 15% of the way across the target, never more. A hint wins nothing and forfeits rings it reaches first. None in red; there the first letter can be bought for half the bullseye.
- Modes: Today (Easy Monday, Medium Tuesday and Wednesday, Hard Thursday and Friday, Expert on the weekend), Endless, and Set a word, which makes a link with the word lightly scrambled. Set words are rated by how common they are and never add to the total.
- Free hints: the spray bottle button. It has no name on screen: the owner wants only the icon, so never print one (the code calls it `maya`). Hints and letters are free and unlimited until red, then letters up to half the word. Separate total. Once a word uses a free hint it stays a free-hints word. Turning it on sprays eight random puffs, swells the foam and squeegees to a mint theme; turning it off splats mud. The face becomes a girl: Mexican, brown skin, long loose dark hair, round black glasses, gold earrings, and a big grin when a word is solved.

## Sounds

- Made in code with the Web Audio API (`sfx` in `index.html`), no sound files. Notes come from one pentatonic scale, higher for hotter colors. A guess, a new ring, a hint, a letter, solving, giving up, a word not accepted, and the spray bottle (spray, foam, squeegee; mud when turned off). Off switch is **Sound on/off** under **?**, saved as `snd`. The iPhone silent switch also mutes it. Under ? a line shows what the phone reports about sound. Known iOS bug (WebKit 291892): Web Audio can go silent in Home Screen apps; reported fixed in iOS 26.2. Lockdown Mode may block it too. Never suggest re-adding the icon as a fix.

## Stats and tips pages

- Stats are saved twice: `stats` (since the last reset) and `all` (never cleared). Every finished Today or Endless word is counted in both by `count()`. Set words aren't counted. Resetting offers an Undo until the page is left.
- Level results, guess ranges, fewest guesses, hints and the share of games with the spray bottle on have only been counted since version 23.
- The ten suggested openers on the Tips page came from testing common words against every secret word. If the word lists or vectors change a lot, work them out again. The example ranks on that page are computed live.

## Ideas not built yet

Sentence clues for the spray bottle mode, past daily words, a hard-limit Darts mode, separate scoring for each meaning of a word, and checking the level lists by how hard words are to guess rather than how common they are.
