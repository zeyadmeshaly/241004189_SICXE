from pathlib import Path

file_path = Path(__file__).resolve().parent.parent/"test"/"test1.asm"

print(file_path)

file = open(file_path)
content = file.read()
print(content)
file.close()