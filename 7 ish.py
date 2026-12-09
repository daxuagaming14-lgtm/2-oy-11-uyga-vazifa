words = ("kitob", "maktab", "dasturlash", "kompyuter")
unlilar = []
for i in words:
  for harf in i:
   if harf in "aouie":
     unlilar.append(harf)
print(unlilar)