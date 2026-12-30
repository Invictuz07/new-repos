f = open("data.txt", "w")
f.write("hello python")
f.close()

f = open("data.txt", "r")
print(f.read())
f.close()

f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

f = open("list.py", "rb")
data = f.read()
print(data)
f.close()