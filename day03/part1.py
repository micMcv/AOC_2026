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

while corners:
   corner = corners.popleft() #top left
   delta = 1
   corner2 = (corner[0] + delta , corner[1] + delta) # bottom right
   while corner2[0] < len(data):
       if corner2 in s and (corner[0], corner[1] + delta) in s and (corner[0] + delta, corner[1]) in s:
           cnt += 1
       delta += 1
       corner2 = (corner[0] + delta , corner[1] + delta)
           
print(cnt)

