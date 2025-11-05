# 25. Write to a Text File
# The `with` statement automatically handles closing the file.
lines_to_write = ["This is the first line.", "This is the second line."]

with open("my_file.txt", "w") as file:
    for line in lines_to_write:
        file.write(line + "\n")

print("File 'my_file.txt' created successfully.")