def valid_pattern(s, k):
    pattern = {}
    for i, char in enumerate(s):
        if char == '?':
            continue
        pos = i % k
        if pos in pattern and pattern[pos] != char:
            return False
        pattern[pos] = char
    return True
    
def barcode_printer(barcodes):
    results = []
    for s in barcodes:
        for k in range(1, len(s) + 1):
            if valid_pattern(s, k):
                results.append(k)
                break
    return sum(results)

with open("./input/day4_input.txt", "r", encoding="utf-8") as file:
    barcodes = [line.strip() for line in file]

def big_barcode_printer(barcodes):
    big_barcode = ''.join(barcodes)

    for k in range(1, len(big_barcode) + 1):
        if valid_pattern(big_barcode, k):
            return k

    return len(big_barcode)

print(big_barcode_printer(barcodes))