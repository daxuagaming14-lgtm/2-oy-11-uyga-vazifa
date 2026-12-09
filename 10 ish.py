grades = (5, 4, 3, 5, 2, 4, 5, 3, 4, 5)

besh = 0
tort = 0
uch = 0
ikki = 0
yigindi = 0

for baho in grades:
    yigindi += baho
    if baho == 5:
        besh += 1
    elif baho == 4:
        tort += 1
    elif baho == 3:
        uch += 1
    elif baho == 2:
        ikki += 1

ortacha = yigindi / len(grades)

print(f"5 baho: {besh} ta")
print(f"4 baho: {tort} ta")
print(f"3 baho: {uch} ta")
print(f"2 baho: {ikki} ta")
print(f"O'rtacha baho: {ortacha}")