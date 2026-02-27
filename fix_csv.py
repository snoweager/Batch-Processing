import re

with open("data.csv", "r", encoding="utf-8") as f:
    content = f.read()

# Replace literal '\n' with real newlines if they exist
content = content.replace("\\n", "\n")

# If everything is one line, try splitting every time a timestamp appears
# (Assumes timestamps are numeric and long)
content = re.sub(r'(\d{10,}),', r'\n\1,', content)

# Remove accidental leading newline
content = content.lstrip()

with open("data_fixed.csv", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed file saved as data_fixed.csv")