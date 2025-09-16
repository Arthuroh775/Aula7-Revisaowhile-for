# Criar um programa em Python que utilize laços de repetição para
# mostrar números de 2 em 2 até o número 10, utilizando tanto for
# quanto while.

contador = 0
while contador <=8: 
    contador+=2 
    print(f"Número(while): {contador}")
for num in range(2,11,2):
    print(f"Números(for):{num}")

