# File Read & Write Challenge 🖋️: 
# Create a program that reads a file 
# and writes a modified version to a new file.


# Step1: Reads a file
with open ("file-1.txt", "r") as file:
    content = file.read()
    print(content)

# Step2: Modified version

content=content.upper()

# Step3: Writes a modified version to a new file

with open ("file-2.txt", "w") as file:
    file.write(content)


# with open ("file-2.txt", "r") as file:
#     content = file.read()
#     print(content)
