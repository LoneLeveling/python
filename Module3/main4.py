import re

text = "apple,banana,orange/grape,mango"
pattern = r","

split_result = re.split(pattern, text)
print("Split result:", split_result)