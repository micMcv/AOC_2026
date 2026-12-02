from input import load_input_from_aoc_website

data = "r" + load_input_from_aoc_website(year = 2026 , day = 2).replace("\n", "")

comb = ["ro","ry","rg","rb","rv","rr",
        "oy","og","ob","ov","or","oo",
        "yg","yb","yv","yr","yo","yy",
        "gb","gv","gr","go","gy","gg",
        "bv","br","bo","by","bg","bb",
        "vr","vo","vy","vg","vb","vv"
        ]
nums = [1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6]

distances = dict(zip(comb,nums))
result = 0

for i in range(len(data) - 1):
    result += distances[data[i] + data[i+1]]

print(result)