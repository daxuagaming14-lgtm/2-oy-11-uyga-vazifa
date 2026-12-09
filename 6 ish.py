sonlar = ()

for i in range(6):
    son = int(input(f"{i + 1}-sonni kiriting: "))
    sonlar += (son,)

yigindi = 0
for son in sonlar:
    if son % 2 == 0:
        yigindi += son

print(f"Juft sonlar yig'indisi: {yigindi}")