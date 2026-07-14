jogador_1 = input("Jogador 1 insira sua escolha: ")
jogador_2 = input("Jogador 2 insira sua escolha: ")

if jogador_1 == jogador_2 :
    print("empate")
elif jogador_1 == "pedra" :
    if jogador_2 == "tesoura" :
        print("jogador 1 venceu")
    elif jogador_2 == "papel" :
        print("jogador 2 venceu")
    else :
        print("jogada invalida")
    
elif jogador_1 == "tesoura" :
    if jogador_2 == "papel" :
        print("jogador 1 venceu")
    elif jogador_2 == "pedra" :
        print("jogador 2 venceu")
    else :
        print("jogada invalida")   
  
elif jogador_1 == "papel" :
    if jogador_2 == "pedra" :
        print("jogador 1 venceu")
    elif jogador_2 == "tesoura" :
        print("jogador 2 venceu")
    else :
        print("jogada invalida")    
else :
        print("jogada invalida")