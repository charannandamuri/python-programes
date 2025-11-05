# 26. Read and Process a File
# Reads the file created above and counts the words.
try:
    word_count = 0
    with open("my_file.txt", "r") as file:
        for line in file:
            print(f"Read line: {line.strip()}")
            word_count += len(line.split())
    
    print(f"\nTotal word count: {word_count}")

except FileNotFoundError:
    print("Error: The file was not found.")