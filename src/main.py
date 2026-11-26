from pathlib import Path

file_path = Path(__file__).resolve().parent.parent/"test"/"actual"/"input4.asm"

print(file_path)

file = open(file_path)

instruction = []

line = file.readline()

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
intermediate = []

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
        address0 = int(operand, 16)
        LOCCTR = address0

    current_address = LOCCTR

    intermediate.append({
        "address": current_address,
        "label": label,
        "opcode": opcode,
        "operand": operand
    })

    if label is not None:
        if label in SYMTAB:
            print("we cant have double duplicates")
        else:
            SYMTAB[label] = LOCCTR

    if opcode in OPTAB:
        if opcode == "CLEAR":
            LOCCTR += 2
        else:
            LOCCTR += 3

    elif opcode == "WORD":
        LOCCTR += 3

    elif opcode == "RESW":
        LOCCTR += 3 * int(operand)

    elif opcode == "RESB":
        LOCCTR += int(operand)

    elif opcode == "BYTE":

        if operand.startswith("C"):
            LOCCTR += len(operand[2:-1])

        elif operand.startswith("X"):
            LOCCTR += len(operand[2:-1]) // 2

    elif opcode == "END":
        pass

length = LOCCTR - address0

for symbol, address in SYMTAB.items():
    print(symbol)
    print(address)
    print(address0)
    print(length)


object_code = []

for instructions in intermediate:

    address = instructions["address"]
    opcode = instructions["opcode"]
    operand = instructions["operand"]

    machine_code = None

    if opcode in OPTAB:

        op = OPTAB[opcode]

        if opcode == "RSUB":
            machine_code = f"{op:02X}0000"

        elif opcode == "CLEAR":
            registers = {
                "A": 0,
                "X": 1,
                "L": 2,
                "B": 3,
                "S": 4,
                "T": 5,
                "F": 6
            }

            register = registers[operand]
            machine_code = f"{op:02X}{register:01X}0"

        else:

            if operand.endswith(",X"):
                symbol = operand[:-2]
                operand_address = SYMTAB[symbol] + 0x8000

            elif operand in SYMTAB:
                operand_address = SYMTAB[operand]

            else:
                operand_address = 0

            machine_code = f"{op:02X}{operand_address:04X}"

    elif opcode == "WORD":
        value = int(operand)
        machine_code = f"{value:06X}"

    elif opcode == "BYTE":

        if operand.startswith("C"):
            value = operand[2:-1]
            machine_code = "".join(
                f"{ord(char):02X}" for char in value
            )

        elif operand.startswith("X"):
            machine_code = operand[2:-1].upper()

    if machine_code is not None:
        object_code.append({
            "address": address,
            "code": machine_code
        })


print("\nOBJECT CODE")

for item in object_code:
    print(f"{item['address']:04X}", item["code"])


program_name = intermediate[0]["label"]
header_record = f"H^{program_name:<6}^{address0:06X}^{length:06X}"


text_records = []
current_record = []
record_start = None
record_length = 0

for item in intermediate:

    opcode = item["opcode"]
    address = item["address"]

    if opcode == "RESW" or opcode == "RESB":

        if current_record:
            text_records.append(
                f"T^{record_start:06X}^{record_length:02X}^" +
                "^".join(current_record)
            )

            current_record = []
            record_length = 0
            record_start = None

    for obj in object_code:

        if obj["address"] == address:

            code = obj["code"]
            code_length = len(code) // 2

            if record_length + code_length > 30:

                text_records.append(
                    f"T^{record_start:06X}^{record_length:02X}^" +
                    "^".join(current_record)
                )

                current_record = []
                record_length = 0
                record_start = None

            if record_start is None:
                record_start = address

            current_record.append(code)
            record_length += code_length

            break


if current_record:

    text_records.append(
        f"T^{record_start:06X}^{record_length:02X}^" +
        "^".join(current_record)
    )


first_instruction = None

for item in intermediate:

    if item["opcode"] == "END":
        if item["operand"] in SYMTAB:
            first_instruction = SYMTAB[item["operand"]]
        break

if first_instruction is None:
    first_instruction = address0

end_record = f"E^{first_instruction:06X}"


print("\nOBJECT PROGRAM")
print("----------------")

print(header_record)

for record in text_records:
    print(record)

print(end_record)
