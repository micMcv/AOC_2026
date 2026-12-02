from input import load_input_from_aoc_website
from helpers import get_ints
from collections import defaultdict

d = defaultdict(int)
data = get_ints(load_input_from_aoc_website(year = 2026, day = 1))

for n in data:
    d[n] += 1

sorted_items = list(sorted(d.items(), key=lambda item: item[1], reverse=True))

print(sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0])