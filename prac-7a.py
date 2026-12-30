list1 = []
list2 = []
f = False

n = int(input("Enter the size of list 1: "))
m = int(input("Enter the size of list 2: "))

for i in range(n):
    a = input("Enter the element you want to add in list 1: ")
    list1.append(a)

print("list 1:", list1)

for i in range(m):
    b = input("Enter the element you want to add in list 2: ")
    list2.append(b)

print("list 2:", list2)

for i in range(n):
    if list1[i] in list2:
        f = True
        break

print("list 1 and list 2 have common value:", f)