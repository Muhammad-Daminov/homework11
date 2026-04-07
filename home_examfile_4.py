text = "Maktabimizda 4 -'a' sinfdagi 17 tadan ortiq oquvchilar imtixondan 86 balldan yuqori ball oldi."
sonlar = []

for i in text.split():
    if i.isdigit():
        sonlar.append(int(i))


son = sorted(sonlar)

print("TRUE") if son == sonlar else print("FALSE")
    
print(" < ".join(map(str, son)))
