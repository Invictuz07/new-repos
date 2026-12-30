import re

# Open the HTML file
with open("9b.html", "r") as file:
    html = file.read()

# Regular expression to find hyperlinks
pattern = r'href=["\'](.*?)["\']'

# Extract all hyperlinks
links = re.findall(pattern, html)

# Display the hyperlinks
print("Hyperlinks found in the HTML file:")

for link in links:
    print(link)