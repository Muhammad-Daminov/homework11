# 2 masala:

str = input(">>> ")
lst = []
num = ""

for i in str:
    if i.isdigit():
        num += i
    else:
        if num:
            lst.append(num)
            num = ""

if num:
    lst.append(num)
print(len(set(lst)))