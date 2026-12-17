"""
Crie um programa que recebe 3 notas de um aluno, 
calcula a média dessas provas e mostre ela pro usuário,
e então utiliza comandos condicionais encadeados para 
jogar na tela se o aluno foi Reprovado (média menor que 5),
 Aprovado ou se ele teve a Nota Perfeita (tirou nota 10 três vezes).

Dica:
Use Variáveis, Input, Print, Float, 1 IF, 1 ELIF, 1 Else"""

nota1 = float(input("Digite sua primeira nota: "))

if nota1 < 0:
    nota1 = 0
    print("Número inválido corrigido para 0 ")
elif nota1 > 10:
    nota1 = 10
    print("Número inválido corrigido para 10 ")

nota2 = float(input("Digite sua segunda nota: "))

if nota2 < 0:
    nota2 = 0
    print("Número inválido corrigido para 0 ")
elif nota2 > 10:
    nota2 = 10
    print("Número inválido corrigido para 10 ")

nota3 = float(input("Digite sua terceira nota: "))

if nota3 < 0:
    nota3 = 0
    print("Número inválido corrigido para 0 ")
elif nota3 > 10:
    nota3 = 10
    print("Número inválido corrigido para 10 ")

media_final = round((nota1 + nota2 + nota3) / 3, 2 )

if media_final < 5:
    print(f"Aluno reprovado, nota F, média {media_final}")
elif media_final < 6 :
    print(f"Aluno aprovado, nota F, média {media_final}")
elif media_final < 7:
    print(f"Aluno aprovado, nota D, média {media_final}")
elif media_final < 8:
    print(f"Aluno aprovado, nota C, média {media_final}")
elif media_final < 9:
    print(f"Aluno aprovado, nota B, média {media_final}")
elif media_final < 10:
    print(f"Aluno aprovado, nota A, média {media_final}")
else:
    print(f"Aluno aprovado, nota perfeita, nota A, média {media_final}")


"""A (9 a 10)
B (8 a 8.9)
C (7 a 7.9)
D (6 a 6.9)
F (Menor que 6)"""
