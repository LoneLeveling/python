import re
#replace a string: re.sub()

text = "The quick brown fox jumps over the lazy brown dog"
pattern = r"brown"

replacement = "red"

new_text = re.sub(pattern,replacement,text)
print("Modified text:", new_text)