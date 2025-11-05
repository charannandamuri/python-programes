# 13. Word Frequency Counter (Dictionary)
# Counts the frequency of each word in a string using a dictionary.
text = "hello world hello python"
word_counts = {}

for word in text.split():
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

print(f"Text: '{text}'")
print(f"Counts: {word_counts}")