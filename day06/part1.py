from collections import deque, defaultdict
from input import load_input_from_aoc_website

data = load_input_from_aoc_website(year = 2026 , day = 6, file=None).strip().splitlines()
dic = defaultdict(set)

for row in data:
    l, r = row.split('-')
    r = r.split(',')
    for num in r:
        dic[l].add(num)
        dic[num].add(l) 

while len(dic) > 9:
    outer = [e for e in dic if len(dic[e]) < 4]
    
    for e in outer:
        dic.pop(e)
        for en in dic:
            if e in dic[en]:
                dic[en].remove(e)
            
print([e for e in dic if len(dic[e]) > 3][0])