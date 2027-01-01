"""Byte-Pair Encoding (BPE) from Lecture 1, kept as simple as possible."""

import re
from collections import Counter

SPACE = "\u2423"  # shows a leading space


def split_words(text):
    """Split into words, keeping the leading space as part of the word."""
    return [w.replace(" ", SPACE) for w in re.findall(r" ?\w+| ?[^\w\s]+", text)]


def merge(symbols, pair):
    """Join every occurrence of the pair into one symbol."""
    out, i = [], 0
    while i < len(symbols):
        if tuple(symbols[i:i + 2]) == pair:
            out.append(symbols[i] + symbols[i + 1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return out


def train(text, k):
    """Learn up to k merges. Returns the vocabulary and the merges in order."""
    # each distinct word as a tuple of characters, with its count
    corpus = {tuple(word): n for word, n in Counter(split_words(text)).items()}
    vocab = sorted({ch for word in corpus for ch in word})
    merges = []

    for _ in range(k):
        pairs = Counter()
        for word, n in corpus.items():
            for pair in zip(word, word[1:]):
                pairs[pair] += n
        if not pairs:
            break
        best = max(pairs, key=pairs.get)  # a tie goes to the pair seen first
        print(f"merge {best[0]} + {best[1]}  (count {pairs[best]})")
        merges.append(best)
        vocab.append(best[0] + best[1])
        corpus = {tuple(merge(word, best)): n for word, n in corpus.items()}

    return vocab, merges


def encode(text, merges):
    """Tokenize new text by replaying the merges in the order they were learned."""
    tokens = []
    for word in split_words(text):
        symbols = list(word)
        for pair in merges:
            symbols = merge(symbols, pair)
        tokens.extend(symbols)
    return tokens


if __name__ == "__main__":
    corpus = "set new new renew reset renew"
    vocab, merges = train(corpus, k=4)
    print("vocabulary:", vocab)
    print("encode ' renew set':", encode(" renew set", merges))
