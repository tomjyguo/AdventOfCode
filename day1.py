def most_common_id(ids):
    counts = {}
    for i in range(len(ids)):
        id = ids[i]
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1
    return sorted(counts, key=counts.get)[:3]

with open("./day1_input.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file]
    
print(most_common_id(lines))