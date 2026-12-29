import time
from tokenizer import train, save, itos

with open("tokenizer_training.txt", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()

start = time.time()
merges = train(text, num_merges=500)
end = time.time()

print("took", end - start, "seconds")

save("vocab.json", merges, itos)
print("saved!")