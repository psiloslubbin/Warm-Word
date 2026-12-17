# Warm Word

A word guessing game about meaning, not spelling. Every guess is ranked by how close it is to the secret word.

Plain static files with no build step for the game itself. The word lists, tests and upload script are in `tools/`, and `CLAUDE.md` explains how it all works. If you change a file, raise the version number in `sw.js` so installed copies update.

## Credits

- Word vectors: a blend of Explosion's `en_vectors` (CC0), from the spaCy `en_core_web_lg` package (MIT), and GloVe (Public Domain Dedication and License), via `wink-embeddings-sg-100d` (MIT)
- Synonym links: WordNet 3.1, Copyright 2011 by Princeton University, used under the WordNet License
- Word list: `an-array-of-english-words` (MIT), ordered with `wordfreq` data (CC BY-SA 4.0)
- Font: Rubik (SIL Open Font License)
