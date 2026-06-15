""" While Loops , Part 2 """

# Continuing the previous practice, we can also use:
command = ""
while True:
    command = input(">>>")
    print(command)
    if command.lower() == "exit":
        break
print("Done")
