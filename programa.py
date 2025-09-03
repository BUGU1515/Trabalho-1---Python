print("Bem-vindo ao Quiz de Conhecimentos Gerais!")
print("Você receberá 3 perguntas. Cada acerto vale 1 ponto.")
print("Para sair a qualquer momento, digite 'sair'.\n")

pontuacao = 0
perguntas = [
    {
        "pergunta": "Qual é a capital do Brasil?",
        "opcoes": ["A) Rio de Janeiro", "B) Brasília", "C) São Paulo"],
        "resposta_correta": "B"
    },
    {
        "pergunta": "Quanto é 5 x 6?",
        "opcoes": ["A) 30", "B) 56", "C) 11"],
        "resposta_correta": "A"
    },
    {
        "pergunta": "Quem escreveu 'Dom Casmurro'?",
        "opcoes": ["A) Machado de Assis", "B) Clarice Lispector", "C) Jorge Amado"],
        "resposta_correta": "A"
    }
]

for i, pergunta in enumerate(perguntas, start=1):
    print(f"\nPergunta {i}: {pergunta['pergunta']}")
    for opcao in pergunta["opcoes"]:
        print(opcao)
    
    while True:
        resposta = input("Digite a letra da sua resposta (A, B, C) ou 'sair' para encerrar: ").strip().upper()

        if resposta == "":
            print("Entrada vazia. Tente novamente.")
            continue
        
        if resposta == "SAIR":
            print("Encerrando o quiz...")
            break
        
        if resposta not in ["A", "B", "C"]:
            print("Opção inválida. Digite A, B ou C.")
            continue

        if resposta == pergunta["resposta_correta"]:
            print("Resposta correta!")
            pontuacao += 1
        else:
            print("Resposta incorreta.")
        break

    if resposta == "SAIR":
        break

print(f"\nPontuação final: {pontuacao} de {len(perguntas)}")
print("Obrigado por jogar o quiz!")