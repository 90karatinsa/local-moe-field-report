"""Count what two MTP draft vocabularies contain, by script.

Usage: python draft_vocab_stats.py vocab.json draft_vocab_latin_tr.bin [mtp-rt/draft_vocab.bin]

vocab.json is tokenizer-compat/vocab.json from Qwen/Qwen4-35B-A3B. A draft vocabulary file is a list of
little-endian uint32 token IDs. The default one is mtp-rt/draft_vocab.bin in
IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored. IDs above the BPE vocabulary are special tokens.
"""
import collections
import json
import struct
import sys
import unicodedata

TURKISH = set("çğıöşüÇĞİÖŞÜ")


def byte_decoder():
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return {chr(c): b for b, c in zip(bs, cs)}


def main(vocab_path, *lists):
    vocab = json.load(open(vocab_path, encoding="utf-8"))
    dec = byte_decoder()
    text = {}
    for s, i in vocab.items():
        try:
            text[i] = bytes(dec[ch] for ch in s).decode("utf-8")
        except (KeyError, UnicodeDecodeError):
            text[i] = None  # part of a multi-byte character
    for path in lists:
        raw = open(path, "rb").read()
        ids = struct.unpack("<%dI" % (len(raw) // 4), raw)
        scripts = collections.Counter()
        turkish = 0
        for i in ids:
            t = text.get(i, "")
            if t is None:
                scripts["partial character"] += 1
                continue
            names = {unicodedata.name(ch, "?").split()[0] for ch in t if ch.isalpha()}
            scripts["+".join(sorted(names)) if names else ("special" if i not in text else "no letters")] += 1
            turkish += any(ch in TURKISH for ch in t)
        print(f"{path}: {len(ids)} tokens, {turkish} with Turkish letters")
        for name, n in scripts.most_common(6):
            print(f"   {name}: {n}")


if __name__ == "__main__":
    main(*sys.argv[1:])
