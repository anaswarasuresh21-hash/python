lines=[]
f=open("sample.txt","r")
for line in f:
    lines.append(line.strip())
f.close()
print(" FILE TO LIST")
print("-------------")
print(lines)
