original = "Hello world"
lowered = original.lower()
print("lowercase:",lowered)
uppered = original.upper()
print("uppercase:", uppered)
messy = "python"
cleaned = messy.strip()
print ("after strip:",cleaned)
text ="java is powerful"
updated = text.replace("java","python")
print("After replaced:"< updated)
sentence = "python is easy to learn"
words = sentence.split()
print("split result:",words)
text = " learning python is fun"
position = text.find("python")
print("found at index:" ,position)
heading = "welcome to python programming"
formatted = heading.title()
print("title case:", formatted)
msg = "hello world"
cleaned=msg.capitalize()
print("capitalize:", cleaned)
greeting ="hello everyone"
print(greeting.startswith("hello"))
print(greeting.startswith("Hi"))
print(greeting.endswith("everyone"))
print(greeting.endswith("Hello"))
sentence ="python is easy.python is powerful. python is popular."
count = sentence.count("python")
print("total count:", count)
name="python"
print(name.isalpha())
mixed = "python3"
print(mixed.isalpha())
num = "2025"
print(num.isdigit())
bad_input =" year2025"
print(bad_input.isdigit())
code ="abc123"
print(code.isalnum())
value ="abc123"
print(value.isalnum())
words = ["python","awesome"]
result ="".join(words)
print(result)