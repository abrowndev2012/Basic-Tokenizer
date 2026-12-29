def merge(tokens, pair ):
    merged: list[str] = []
    i = 0
    while i < len(tokens):
        if i < len(tokens) - 1 and tokens[i] == pair[0] and tokens[i + 1] == pair[1]:
            merged.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            merged.append(tokens[i])
            i += 1
    return merged

def train(text, num_merges):
    tokens = list(text)
    vocab = sorted(set(text))
    merges = []

    for _ in range(num_merges):
        pairs = {}
        for pair in zip(tokens, tokens[1:]):
            pairs[pair] = pairs.get(pair, 0) + 1
        best = max(pairs, key=pairs.get)
        merges.append(best)
        tokens = merge(tokens, best)
        vocab.append(best[0] + best[1])



    return merges, vocab

def encode(text, merges, vocab):
    pieces = list(text)
    for pair in merges:
        pieces = merge(pieces, pair)

    tokens = []
    for token in pieces:
        tokens.append(vocab.index(token))
    return tokens

def decode(tokens, vocab):
    decoded = ""
    for token in tokens:
        decoded += vocab[token]
    return decoded