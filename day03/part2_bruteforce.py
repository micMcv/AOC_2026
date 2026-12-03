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

# UGLY AND SLOW BUT WORKS

while corners:

    corner = corners.popleft() #top left
    y = corner[0]
    x = corner[1]
    delta = 1
    while delta < l:
        d = 0
        
        while d <= (delta):
            cornerOR = (y + d, x + delta) # top right
            cornerUR = (y + delta + d, x + delta - d) # bottom right
            cornerUL = (y  + delta, x - d) # bottom left
            if cornerOR in s and cornerUL in s and cornerUR in s:
                cnt += 1
            d += 1
        d = 1
        while d <= (delta-1):
            cornerOR = (y + d, x - delta) 
            cornerUR = (y + delta + d, x - delta + d) 
            cornerUL = (y  + delta, x + d) 
            if cornerOR in s and cornerUL in s and cornerUR in s:

                cnt += 1
            d += 1

        delta += 1 
                 
print(cnt)