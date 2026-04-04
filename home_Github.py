import json

# 1 masala:

# f = open("academy.json", "r")

    
#     for i in json.load(f)["branches"]:
#         print(i["name"])


#========================================================================

# 2 masala:

# f = open("academy.json", "r")

# for i in json.load(f)["branches"]:
#     for x in i["teachers"]:
#         if x["subject"].lower() in "python":
#             print(x)

# f.close()

# =======================================================================
 
# 3 masala:

# f = open("academy.json", "r")



# new = json.load(f)
# for i in new["branches"]:
#     print(f"{i["name"]} Filialida: {len(i["students"])} nafar student ")
# f.close()

# =========================================================================

# 4 masala:

# f = open("academy.json", "r")

# max_payment = ("", "", 0)
# for i in json.load(f)["branches"]:
#     for x in i["students"]:
#         if x["payment"] > max_payment[2]:
#             max_payment = (i["name"],x["name"],x["payment"])
# print(max_payment[0], max_payment[1],max_payment[2])

#===============================================================================

# 5 masala:

# f = open("academy.json", "r")

# new = json.load(f)

# for i in new["branches"]:
#     total = sum(student["payment"] for student in i["students"])
#     print(i["name"],total )

#=================================================================================

# 6 masala:

# f = open ("academy.json", "r")

# for i in json.load(f)["branches"]:
#     for x in i["teachers"]:
#         if x["experience"] >= 5:
#             print(i["name"], x)

# =======================================================================================

#  7 masala:

f = open ("academy.json", "r")

for i in json.load(f)["branches"]:
    python = True

    for x in i["students"]:
        if x["course"] != "Python":
            python = False
            break
    if python:
        print(f"{i["name"]} filialida faqat Python kursi oqitiladi") 
