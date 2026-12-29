# simple pair tokenizer

a small tokenizer written from scratch in python, with no libraries. it learns which letters often sit next to each other, then uses those pairs to turn text into numbers and back.

## how it works

- **train** counts every pair of letters, keeps the ones that show up at least twice, and makes a vocabulary of single letters and pairs
- **encode** splits text into those pieces and swaps each one for its number
- **decode** turns the numbers back into the original text

## how to run

```
python3 test.py
```

## example

```python
import tokenizer

list_pairs, vocab = tokenizer.train("hello world, the old man held the cold door")

tokens = tokenizer.encode("hello world", list_pairs, vocab)
print(tokens)  # [14, 7, 7, 10, 0, 13, 16, 17]

print(tokenizer.decode(tokens, vocab))  # hello world
```

## limitations

- tokens are 2 letters long at most
- it can't encode characters that weren't in the training text

## next steps

- repeat the merging so tokens can get longer (byte pair encoding)
- start from bytes so any text works
