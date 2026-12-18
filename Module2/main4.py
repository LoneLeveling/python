#Below we have an example showing how we split a string, fetch a particular part of it and convert that part to upper case and also finding the length of it.
str = "A local procedure call is a function"
print(len((str.split(" ")[2]).upper())) #prints "procedure"
