from pathlib import Path

file_path = Path(__file__).resolve().parent.parent/"test"/"test1.asm"

print(file_path)

file = open(file_path)

# content = file.read() this reads the entire file i want to read line by line 
# print(content)

instruction = [] 

line = file.readline() 
# print(line) this prints line by line very inefficient outside of a loop 

while line:
    line = line.strip()

    if line:
        instruction.append(line)

    line = file.readline()
 
file.close()

OPTAB = {
    "ADD": 0x18, "AND": 0x40, "COMP": 0x28, "DIV": 0x24,
    "J": 0x3C, "JEQ": 0x30, "JGT": 0x34, "JLT": 0x38,
    "JSUB": 0x48, "MUL": 0x20, "OR": 0x44, "SUB": 0x1C,
    "LDA": 0x00, "LDB": 0x68, "LDCH": 0x50, "LDL": 0x08,
    "LDS": 0x6C, "LDT": 0x74, "LDX": 0x04,
    "STA": 0x0C, "STB": 0x78, "STCH": 0x54, "STL": 0x14,
    "STS": 0x7C, "STSW": 0xE8, "STT": 0x84, "STX": 0x10,
    "RD": 0xD8, "TD": 0xE0, "TIX": 0x2C, "WD": 0xDC,
    "RSUB": 0x4C,
    "CLEAR": 0xB4,
}

directives = ["START", "END", "WORD", "RESW", "RESB", "BYTE"]
SYMTAB = {}
LOCCTR = 0
address0 = 0



for instructions in instruction:
    parts = instructions.split()

    label = None
    opcode = None
    operand = None

    if len(parts) == 3:
        label = parts[0]
        opcode = parts[1]
        operand = parts[2]

    elif len(parts) == 2:

        if parts[0] in OPTAB or parts[0] in directives:

            label = None
            opcode = parts[0]
            operand = parts[1]
        else:
            label = parts[0]
            opcode = parts[1]
            operand = None

    elif len(parts) == 1:
        label = None
        opcode = parts[0]
        operand = None

    elif len(parts) == 0:
        label = None
        opcode = None
        operand = None

    print("label =", label)
    print("opcode = ", opcode)
    print("operand =", operand)

    if opcode == "START":
        address0 = int(operand,16) #3a4an ne2ol python en el string da hexadecimal
        LOCCTR = address0

    if label is not None:
        if label in SYMTAB:
            print("we cant have double duplicates")

        else:
            SYMTAB[label] = LOCCTR

    if opcode in OPTAB:
        LOCCTR += 3 #kol instruction 3 bytes fa el location counter beyzed 3 bytes

    elif opcode == "WORD":
        LOCCTR +=3 #3a4an word 3 bytes

    elif opcode == "RESW":
        LOCCTR += 3 * int(operand) #3a4an RESW 3 bytes kol word

    elif opcode == "RESB":
        LOCCTR += int(operand) #RESB beta5od 3aded el bytes el matloba
    elif opcode == "BYTE": 

        if operand.startswith("C"):
            LOCCTR += len(operand[2:-1])

        elif operand.startswith("X"):
            LOCCTR += len(operand[2:-1])//2
    elif opcode == "END":
        pass #end me4 beyet3melha store

length = LOCCTR - address0

for symbol, address in SYMTAB.items(): #symbol betsalem address
    print(symbol)
    print(address)
    print(address0)
    print(length)
    








