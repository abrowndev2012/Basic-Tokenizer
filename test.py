import tokenizer

train_text = "hello world, the old man held the cold door"
text = "hello world"

list_pairs, vocab = tokenizer.train(train_text)
tokens = tokenizer.encode(text, list_pairs, vocab)
decoded = tokenizer.decode(tokens, vocab)

print(vocab)
print(tokens)
print(str(decoded).capitalize())