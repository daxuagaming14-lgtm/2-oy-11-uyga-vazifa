numbers = (14, 7, 22, 9, 31, 16, 5, 40, 11)
juft_soni = 0
toq_soni = 0
juft_yigindi = 0
toq_yigindi = 0


for i in numbers:
  if i % 2 == 0:
    juft_soni += 1
    juft_yigindi += i

  else:
    toq_soni +=1
    toq_yigindi += i


print(f"Juft sonlar soni: {juft_soni} ")
print(f"Toq sonlar soni: {toq_soni} ")
print(f"Juft sonlar yigindisi: {juft_yigindi} ")
print(f"Toq sonlar yigindisi: {toq_soni} ")