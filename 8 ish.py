words = ("olma", "kompyuter", "kitob", "dasturlash", "python")
eng_uzun = words[0]
for i in words:
  if len(i)>len(eng_uzun):
    eng_uzun = i

print(f"Eng uzun so'z: {eng_uzun}")
  

