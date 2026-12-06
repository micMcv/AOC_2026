from input import load_input_from_aoc_website
from collections import deque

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
q.append(0)

seen = {0}

while q:
    nxt = q.popleft()

    for instruction in instructions:
        number = processInstruction(nxt, instruction)
        if number <= 9999 and number not in seen:
            q.append(number)
            seen.add(number)          

print(sum(seen))