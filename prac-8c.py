f=open("data.txt","r")
n=int(input("enter n: "))
lines=f.readline()
for line in lines[-n]:
    print(line,end=" ")

f.close()
