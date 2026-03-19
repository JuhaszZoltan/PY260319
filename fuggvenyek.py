from random import shuffle

# függvények / metódusok / szubrutiok / alprogramok
def osszeadas(a:int, b:int):
  return a + b
def koszones(nev:str):
  print(f'Hello, {nev}!')
def sorosol(mennyibol:int, mennyit:int) -> list[int]:
  szamok = []
  for x in range(mennyibol + 1):
    szamok.append(x)
  shuffle(szamok)
  return szamok[0:mennyit]

osszeg:int = osszeadas(10, 2)
print(osszeg)
koszones('Zoltan')
nyeroszamok = sorosol(35, 7)
print(nyeroszamok)
