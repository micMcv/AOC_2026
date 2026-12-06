from collections import deque
from input import load_input_from_aoc_website

instructions = load_input_from_aoc_website(year = 2026 , day = 5, file=None).strip().replace('[', '').replace(']','').split()

def processInstruction(num, instr):

    if len(instr) == 1:
        return num * 10 + int(instr)
    if '*' in instr:
           return num * int(instr[1:]) 
    if '/' in instr:
           return num // int(instr[1:]) 
    if '->' in instr:
           a,b = instr.split("->")
           return int(str(num).replace(a,b)) 
    if instr == 'bksp':
         return num // 10
    
    return int(oct(num)[2:])

q = deque()
q.append((0,0))
seen = {0}

while q:
    x,y = q.popleft()

    if x < 3:
        for instruction in instructions:
            number = processInstruction(y, instruction)
            if number not in seen:
                q.append((x + 1,number))
                seen.add(number)          

print(sum(seen))
