#Regex in python
import re
text = "Server01 failed with error 404"
pattern=r"\d+"
result = re.search(pattern,text) #NOTE: re.search() return the first match(digits faced) only
if result:
    print(result.group())
else:
    print("Pattern not found")
#Note: To get all the digits from a string we use findAll()
pattern=r"\d+"
result = re.findall(pattern,text)
if result:
    print(result)
else:
    print("Pattern not found")