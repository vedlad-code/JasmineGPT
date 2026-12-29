from tokenizer import load

merges, itos = load("vocab.json")
# print(len(itos))

from tokenizer import encode, decode

test_text = "Emma Woodhouse, handsome, clever, and rich"
ids = encode(test_text, merges)
print(len(test_text))
print(len(ids))
print(ids)
print(decode(ids, itos))