import re

# Function to count the occurrences of a specific word in a file
def count_word(filename, word):
    with open(filename, "r") as f:
        text = f.read()

    # \b ensures exact word matching
    matches = re.findall(f"\\b{word}\\b", text, re.IGNORECASE)
    return len(matches)


file_name = "search_text.txt"
search_word = "python"

count = count_word(file_name, search_word)

print(f"The word '{search_word}' appears {count} times in the file.")