from input import load_input_from_aoc_website

data = load_input_from_aoc_website(year = 2026 , day = 4).strip().splitlines()
result = 0

def isLengthPossible(bc, n, chars):
    for i,c in chars:
        for index in range(i + n, len(bc), n):
            if bc[index] not in ('?',c): return False
    return True

def findShortestLength(bc):   
    chars = [(i,c) for i,c in enumerate(bc) if c != '?']

    if len(chars) < 2: return 1
    
    for n in range(1 , len(bc)):
        if isLengthPossible(bc, n, chars): return n

    return len(bc)

for barcode in data:
    result += findShortestLength(barcode)

print(result)