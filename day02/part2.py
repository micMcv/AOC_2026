from input import load_input_from_aoc_website
# from collections import Counter

data =  load_input_from_aoc_website(year = 2026 , day = 2).replace("\n", "")

# WE CAN SIMPLY COUNT THE CHARS BECAUSE ITS THE SAME AS 
# cnt = Counter(data)
# print(6*(cnt['r'] + cnt['v'] - 1 + cnt['b'] -1 + cnt['g'] -1 + cnt['y'] -1 + cnt['o'] - 1) + 25)

print(6*(len(data) -5) + 25)

# OBVIOUSLY CAN BE FURTHER SIMPLYFIED

print(6 * len(data) - 5)