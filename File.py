file = open("example.txt", "r")

stack = []
stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)

print("Stack after pushing elements: ", stack)

for item in stack:
    file.write(str(item) + "\n")

file.close()

with open("example.txt", "r") as file:
    print("Contents of the file:")
    for line in file:
        print(line.strip())