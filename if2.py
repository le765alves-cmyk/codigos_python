""" 
Imagine que você está programando um jogo em que o protagonista pode atirar flechas. 
Se o protagonista tem flechas o suficiente para derrotar um inimigo, ele ganha o jogo, se não tem, ele perde.

Como ficaria o programa desse jogo?
Você pode escolher a quantidade de flechas e de pontos de vida do inimigo. Cada flecha tira um ponto de vida.
Use if, print e variável """
boss_life = 100
minhas_flechas = 200
if minhas_flechas == boss_life:
  print("Boss derrotado, não sobraram flechas")
if minhas_flechas < boss_life: 
  boss_life -=  minhas_flechas
  minhas_flechas = 0
  print(f"Você perdeu, tem {minhas_flechas} flechas e o Boss ficou com {boss_life} de vida ")
if minhas_flechas > boss_life:
  minhas_flechas -= boss_life
  boss_life = 0
  print(f"Você venceu, tem {minhas_flechas} flechas sobrando e o Boss ficou com {boss_life} de vida ")
