

import time

# Define um contador para limitar os ciclos (ou use 'while True:' para rodar infinitamente)
ciclos = 0
max_ciclos = 3

print("Iniciando o semáforo...\n")

for ciclos in range(3):
    print(f"--- Ciclo {ciclos + 1}")
    
    print("🟢 VERDE - Siga em frente!")
    time.sleep(5)  # Aguarda 5 segundos

    print("🟡 AMARELO - Atenção, reduza a velocidade!")
    time.sleep(2)  # Aguarda 2 segundos

    print("🔴 VERMELHO - Pare!")
    time.sleep(5)  # Aguarda 5 segundos 

print("Semáforo desligado.")
