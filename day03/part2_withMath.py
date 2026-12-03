from collections import deque
from input import load_input_from_aoc_website

data = load_input_from_aoc_website(year = 2026 , day = 3).strip().splitlines()
l = len(data)
corners = deque()

for i in range(l):
    for j in range(l):
        if data[i][j] == "#":
            corners.append((i,j))

cnt = 0
s = set(corners)

# BETTER APPROACH - MISSING POINTS CAN THE CALCULATED FROM GIVEN TWO POINTS AND LOOKED UP IF EXISTS

while corners:

    corner = corners.popleft()
    s.remove(corner)
    y0 = corner[0]
    x0 = corner[1]

    for c in corners:

        y1 = c[0]
        x1 = c[1]
        dy = y0 - c[0]
        dx = x0 - c[1]

        if (y0+dx,x0-dy) in s and (y1+dx, x1-dy) in s:
            cnt +=1

print(cnt)
