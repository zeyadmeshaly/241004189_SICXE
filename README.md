# SIC/XE Assembler

## Description
A Python-based SIC/XE assembler project. The goal is to develop an assembler that reads SIC/XE assembly language instructions and translates them into machine code.

## Current Progress

- [x] Open an assembly source file.
- [x] Read the entire file.
- [x] Print the assembly code to the terminal.
- [x] Read assembly instructions line by line.
- [x] Extract labels, opcodes, and operands.
- [x] Build the Symbol Table.
- [x] Implement Pass 1.
- [x] Implement Pass 2.
- [x] Generate Object Code.

## Project Structure

```text
241004189_SICXE/
├── src/
│   └── main.py
├── test/
│   └── test1.asm
└── README.md
```

## Requirements

- Python 3.x

## How to Run

1. Clone the repository.
2. Open the project in VS Code.
3. Run the Python program:

   ```bash
   python src/main.py
   ```

## Sample Assembly Input

```asm
DEMO    START   1000
FIRST   LDA     ALPHA
        ADD     ONE
        STA     ALPHA
        LDCH    STR,X
        RSUB
ALPHA   RESW    1
ONE     WORD    1
STR     BYTE    C'AB'
        END     FIRST
```

## Technologies

- Python
- SIC/XE Assembly Language

## Author

Developed as part of a SIC/XE assembler project.