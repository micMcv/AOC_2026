from collections import defaultdict
import numpy as np

def fillDictionary(data):
    d = defaultdict(set)
    for row in data:
        l, r = row.split('-')
        r = r.split(',')
        for num in r:
            d[l].add(num)
            d[num].add(l)
    return d 

def getIndicesOf1and2026(d):
    grid = []
    corner = [c for c in d if len(d[c]) == 2][0]
    visited = {corner}
    curr = d[corner].pop()
    row = [corner, curr]
    visited.add(curr)
    while len(row) < 41:
        nxt = [c for c in d[curr] if c not in visited and len(d[c]) <= 3][0]
        row.append(nxt)
        visited.add(nxt)
        curr = nxt
    grid.append(row)
    nextRow = []
    while len(grid) < 41:
        for c in row:
            itemBelow = [i for i in d[c] if i not in visited][0]
            visited.add(itemBelow)
            nextRow.append(itemBelow)
        row = nextRow
        grid.append(nextRow)
        nextRow = []

    grid = np.asarray(grid)
    for k in range(4):
        rot = np.rot90(grid, k)
        for arr in (rot, np.fliplr(rot)):
            pos1 = np.argwhere(arr == '1')[0]
            pos2 = np.argwhere(arr == '2')[0]
            pos3 = np.argwhere(arr == '3')[0]

            if pos1[0] < pos3[0] and pos2[0] < pos1[0] and pos1[1] < pos3[1] and pos3[1] < pos2[1]:
                pos2026 = np.argwhere(arr == '2026')[0]
                return [pos1, pos2026]

def calcOffset(indices):
    dy = 47 - indices[0][0] 
    dx = 30 - indices[0][1] 
    return (dy, dx)