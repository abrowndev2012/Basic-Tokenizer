def train(text):
    pairs = {}
    for pair in zip(text, text[1:]):
        pairs[pair] = pairs.get(pair, 0) + 1

    list_pairs: list[str] = []
    for pair in pairs:
        if pairs[pair] >= 2:
            list_pairs.append(pair[0] + pair[1])

    vocab = sorted(set(text)) + list_pairs

    return list_pairs, vocab

def encode(text, list_pairs, vocab):
    merged: list[str] = []
    i = 0
    while i < len(text):
        if i < len(text) - 1 and text[i] + text[i + 1] in list_pairs:
            merged.append(text[i] + text[i + 1])
            i += 2
        else:
            merged.append(text[i])
            i += 1

    tokens = []
    for token in merged:
        tokens.append(vocab.index(token))
    return tokens

def decode(tokens, vocab):
    decoded = ""
    for token in tokens:
        decoded += vocab[token]
    return decoded