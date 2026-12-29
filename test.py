import tokenizer
from datasets import load_dataset

print("Loading dataset, you may get a warning.")
print("The warning is to be ignored:")

dataset = load_dataset(
    "HuggingFaceFW/fineweb-edu",
    name="sample-10BT",
    split="train",
    streaming=True,
)

train_text = "\n".join(row["text"] for row in dataset.take(50))
text = """The lighthouse had been automated for eleven years, but nobody told Otto, mainly because Otto was a crab
Every night he climbed the 212 steps, sat next to the giant bulb, and waited. At 8:04 it switched on, and Otto raised one claw like yep, that was me
He took the job seriously. No days off, no complaints, one lunch break (algae)
Then one night a storm hit, and 8:04 came and went in the dark. Otto stared at the bulb. The bulb did not care. Somewhere out in the black water, a boat horn sounded, small and lost
So Otto did what any professional would do: he panicked, ran in a circle, and fell off the ledge onto a dusty red switch labelled MANUAL
The light roared on. Out at sea, a fishing boat swung hard left and missed the rocks by about the length of a crab
In the morning a repairman showed up, found the switch flipped, and frowned at the locked door, the empty room, and the tiny wet footprints going up all 212 steps
He thought about it for a while. Then he took out his logbook, and under "keeper on duty," where it had said NONE for eleven years, he wrote one crab
He left a sandwich too
That night at 8:04 the light came on by itself, right on time. Otto raised his claw."""

merges, vocab = tokenizer.train(train_text, 200)
tokens = tokenizer.encode(text, merges, vocab)
decoded = tokenizer.decode(tokens, vocab)

print(tokens)
print(decoded)
assert decoded == text