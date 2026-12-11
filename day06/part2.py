from day06.functions import fillDictionary, getIndicesOf1and2026, calcOffset
from input import load_input_from_aoc_website

data = load_input_from_aoc_website(year = 2026 , day = 6, file=None).strip().splitlines()

dic = fillDictionary(data)
indices = getIndicesOf1and2026(dic)
dy, dx = calcOffset(indices)

print(indices[1][0] + dy, indices[1][1] + dx)