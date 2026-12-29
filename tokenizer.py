import json

BASE_CHARS = ['\n', '\t', ' ',
 '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',
 '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
 ':', ';', '<', '=', '>', '?', '@',
 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
 '[', '\\', ']', '^', '_', '`',
 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
 '{', '|', '}', '~', "<UNK>"]


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
#  character to integer and integer to character mapping
#  eg a ----> 39 ===> in dict string to int (stoi)
#  eg 39 ----> a ===> in dict int to string (itos)
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


stoi = {ch:i for i, ch in enumerate(BASE_CHARS)}
itos = {i:ch for i, ch in enumerate(BASE_CHARS)}


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# print(stoi)
# print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
# print(itos)
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
#  func encode takes x, for each char in x it finds that char as a key in stoi and assigns it a int value at that key. (character level tokenisation)
#  func decode takes x, for each int in x it finds that int as a key in itos and assigns it a char value at that key.

# encode = lambda x : [stoi[ch] for ch in x]
# decode = lambda x : "".join([itos[i] for i in x])

# test endode and decode function 

# user = input("input: ")
# encoding = encode(user)
# decoding = decode(encoding)

# print(encoding)
# print(decoding)
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


def get_pair_count(ids):
    counts = {}

    for i in range(len(ids)-1):
        pairs = (ids[i], ids[i+1])

        if pairs in counts:
            counts[pairs] += 1
        else:
            counts[pairs] = 1
    
    return counts


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# test get_pair_count()
# test_ids = [5, 2, 2, 7, 5, 2]
# print(get_pair_count(test_ids))
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


def merge(ids, pair, new_id):
    new_ids = []
    i = 0

    while i < len(ids):
        if (i < len(ids) - 1) and (ids[i] == pair[0]) and (ids[i+1] == pair[1]):
            new_ids.append(new_id)
            i += 2
        else:
            new_ids.append(ids[i])
            i += 1

    return new_ids


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# test merge()
# test_ids = [5, 2, 2, 7, 5, 2]
# print(merge(test_ids, (5, 2), 99))
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


def train(text, num_merges):
    ids = [stoi.get(ch, stoi["<UNK>"]) for ch in text]
    merges = {}
    next_id = len(BASE_CHARS)

    for step in range(num_merges):
        counts = get_pair_count(ids)
        if not counts:
            break

        best_pair = max(counts, key=counts.get)
        ids = merge(ids, best_pair, next_id)
        merges[best_pair] = next_id
        itos[next_id] = itos[best_pair[0]] + itos[best_pair[1]]
        next_id += 1

    return merges


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# merges = train("aaabdaaabac", num_merges=3)
# print(merges)
# print(merges.items())
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


def encode(text, merges):
    ids = [stoi.get(ch, stoi["<UNK>"]) for ch in text]
    for pair , new_id in merges.items():
        ids = merge(ids, pair, new_id)
    
    return ids

def decode(ids, itos):
    return "".join(itos[i] for i in ids)


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# merges = train("aaabdaaabac", num_merges=3)
# encoded = encode("aaabdaaabac", merges)
# decoded = decode(encoded)

# print(encoded)   # should be a SHORT list, way fewer than 11 items (the original length)
# print(decoded)   # should print back exactly: aaabdaaabac

# print(encode("hello 😀", merges))
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-


def merges_to_savable(merges):
    return {f"{pair[0]},{pair[1]}": new_id for pair, new_id in merges.items()}


def savable_to_merges(saved):
    result = {}
    for key_str, new_id in saved.items():
        parts = key_str.split(",")     
        pair = (int(parts[0]), int(parts[1]))
        result[pair] = new_id
    return result

def save(filename, merges, itos):
    data = {
        "merges" : merges_to_savable(merges),
        "itos" : itos
    }
    with open(filename, "w") as f:
        json.dump(data, f)

def load(filename):
    with open(filename, "r") as f:
        data = json.load(f)

    merges = savable_to_merges(data["merges"])
    itos = {int(k) : v for k, v in data["itos"].items()}

    return merges, itos


# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-
# merges = train("aaabdaaabac", num_merges=5)
# save("vocab.json", merges, itos)
# loaded_merges, loaded_itos = load("vocab.json")
# print(loaded_merges)
# print(loaded_merges == merges)
# print(loaded_itos)
# print(loaded_itos == itos)
# -X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-X-

# stoi = {ch : i for i, ch in loaded_itos.items()}


