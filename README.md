# bpe tokenizer

a small byte pair encoding (BPE) tokenizer written from scratch in python. the tokenizer itself uses no libraries, only the test script does (to download training text). it finds the pieces of text that sit next to each other most often, glues them into bigger pieces, then uses those pieces to turn text into numbers and back.

## how it works

- **train** starts from single characters, finds the most common pair, glues it into one piece, and repeats. it saves every merge in order and adds each new piece to the vocabulary
- **encode** replays those merges on new text, then swaps each piece for its number
- **decode** turns the numbers back into the original text

## how to run

```
pip install datasets
python3 test.py
```

`test.py` streams the first 50 documents of [fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu) from hugging face, so it needs an internet connection. it trains on them with 200 merges, prints the last 50 pieces it learned and how many tokens a short story turns into, then checks that decoding gives back the exact same text.

with 200 merges, the 1187 character story becomes 645 tokens.

## example

```python
import tokenizer

merges, vocab = tokenizer.train("hello world, the old man held the cold door", 10)

tokens = tokenizer.encode("hello world", merges, vocab)
print(tokens)  # [23, 0, 13, 17, 15]

print(tokenizer.decode(tokens, vocab))  # hello world
```

## limitations

- training is slow on big texts, because it recounts every pair after each merge
- it can't encode characters that weren't in the training text

## next steps

- start from bytes so any text works
- make training faster