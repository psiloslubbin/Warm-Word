#!/bin/bash
# Downloads what build.py needs (about 1 GB unpacked) into tools/words/.data, which git ignores.
set -e
cd "$(dirname "$0")"; mkdir -p .data; cd .data
pip install --break-system-packages -q numpy msgpack wordfreq==3.1.1 lemminflect==0.2.3 gensim || pip install -q numpy msgpack wordfreq==3.1.1 lemminflect==0.2.3 gensim
for p in wink-embeddings-sg-100d@1.1.0 an-array-of-english-words@2.0.0 wordnet-db@3.1.14; do
  d=${p%@*}; [ -d "$d" ] || { f=$(npm pack "$p" 2>/dev/null | tail -1); mkdir "$d"; tar xzf "$f" -C "$d" --strip-components=1; rm "$f"; }
done
if [ ! -d lg ]; then
  u=https://github.com/explosion/spacy-models/releases/download/en_core_web_lg-3.8.0/en_core_web_lg-3.8.0-py3-none-any.whl
  # the file is 400 MB and the connection can drop, so resume until it is whole
  for i in $(seq 20); do curl -sL -C - -o lg.whl "$u" && break; done
  unzip -tq lg.whl; unzip -qo lg.whl '*/vocab/vectors' '*/vocab/key2row' -d lg; rm lg.whl
fi
echo ready
