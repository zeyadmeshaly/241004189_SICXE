from pathlib import Path

file_path = Path(__file__).resolve().parent.parent/"test"/"test1.asm"

print(file_path)

file = open(file_path)

# content = file.read() this reads the entire file i want to read line by line 
# print(content)

line = file.readline() 
# print(line) this prints line by line very inefficient outside of a loop 

while line:
    print(line)
    line = file.readline()
 
file.close()