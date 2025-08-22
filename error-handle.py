x = input("Enter a filename: ")


try:
    with open(x, "r") as file:
        data = file.read()
        print("\nFile content:\n")
        print(data)
except FileNotFoundError:
    print(f"{x} doesn’t exist. Please check the filename.")
except PermissionError:
    print(f"{x} exists but can't be read. Please check your access rights.")