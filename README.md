# LLM Learning

My notes while learning how LLMs work, one lecture at a time.

## Lectures

1. **Subword Tokenization and Byte-Pair Encoding**
   - [PDF](Lecture%2001%20-%20Subword%20Tokenization%20and%20BPE.pdf) or [Word](Lecture%2001%20-%20Subword%20Tokenization%20and%20BPE.docx): typed notes, with my handwritten pages at the end
   - [bpe.py](bpe.py): the BPE algorithm with a small example

## Source

The notes and examples follow Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/).

## Run the example

Needs Python 3, nothing to install.

```bash
python3 bpe.py
```

It learns 4 merges from `set new new renew reset renew`, then tokenizes ` renew set`.
