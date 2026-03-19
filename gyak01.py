from random import randint

def feladat01() -> None:
  sec:int = int(input('másodperc: '))
  min:int = sec // 60
  sec %= 60
  print(f'{min} perc {sec} másodperc')


def feladat02() -> None:
  hvsz:int = 0
  for _ in range(5):
    x:int = randint(1, 10)
    y:int = randint(1, 10)
    v:int = int(input(f'{x} * {y} = '))
    if x*y == v:
      print('helyes válasz!')
      hvsz += 1
    else: print(f'helytelem, a jó válasz: {x*y}')
  print(f'eredmény: 5/{hvsz} helyes')
  if hvsz == 5: print('KIVÁLÓ MUNKA!')
  elif hvsz == 0: print('EZ MOST NEM SIKERÜLT, GYAKOROLJ MÉG!')


class Film:
  def __init__(self, sor:str):
    v:list[str] = sor.strip().split(';')
    self.ev:int = int(v[0])
    self.cim:str = v[1]
    self.rendezo:str = v[2]
    self.hossz:int = int(v[3])


def feladat03() -> None:
  filmek:list[Film] = []
  file = open('movies.txt')
  for s in file: filmek.append(Film(s))

  print('#3.1: Filmek száma')
  print(f'Az állományban összesen {len(filmek)} film szerepel')

  print('#3.2: Leghosszabb film')
  maxi:int = 0
  for i in range(1, len(filmek)):
    if filmek[i].hossz > filmek[maxi].hossz:
      maxi = i
  print(f'Cím: {filmek[maxi].cim}')
  print(f'Hossz: {filmek[maxi].hossz} perc')

  print('#3.3: 2010 után megjelent filmek')
  for f in filmek:
    if f.ev > 2010:
      print(f'- {f.cim}')

  print('#3.4: Rendező keresése')
  rendezo:str = input('Kérem a rendező nevét: ')
  fsz:int = 0
  for f in filmek:
    if f.rendezo == rendezo:
      fsz += 1
  if fsz > 0: print(f'A rendezőnek {fsz} filmje szerepel az állományban.')
  else: print('Nincs ilyen rendező az adatok között')

  print('#3.5: Termékeny rendezők (legalább 2 film)')
  rendezok:dict[str, int] = {}
  for f in filmek:
    if f.rendezo not in rendezok.keys():
      rendezok[f.rendezo] = 0
    rendezok[f.rendezo] += 1
  for k, v in rendezok.items():
    if v >= 2: print(f'- {k}')