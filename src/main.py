from pathlib import Path

file_path = Path(__file__).resolve().parent.parent/"test"/"test1.asm"

print(file_path)

file = open(file_path)

# content = file.read() this reads the entire file i want to read line by line 
# print(content)

"""
testinggggggg 

goku = []
goku.append("super saiyan")
goku.append("super saiyan 2")
goku.append("super saiyan 3")

print(goku)

"""

instruction = [] 

line = file.readline() 
# print(line) this prints line by line very inefficient outside of a loop 

while line:
    line = line.strip()

    if line:
        instruction.append(line)

    line = file.readline()
 
file.close()

for instruction in instruction:
    parts = instruction.split()

    if len(parts) == 3:
        label = parts[0]
        opcode = parts[1]
        operand = parts[2]

    elif len(parts) == 2:
        label = None
        opcode = parts[0]
        operand = parts[1]

    elif len(parts) == 1:
        label = None
        opcode = None
        operand = parts[0]

    elif len(parts) == 0:
        label = None
        opcode = None
        operand = None

    print("label =", label)
    print("opcode = ", opcode)
    print("operand =", operand)