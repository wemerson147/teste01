def quiz_historia_brasil():
    print("Bem-vindo ao Quiz de História do Brasil!")
    print("Responda às perguntas com a letra correspondente (a, b, c ou d). Boa sorte!\n")

    score = 0
    total_perguntas = 10

    perguntas = [
        {
            "pergunta": "1. Quem é considerado o descobridor oficial do Brasil?",
            "opcoes": {
                "a": "Cristóvão Colombo",
                "b": "Pedro Álvares Cabral",
                "c": "Duarte Coelho",
                "d": "Fernão de Magalhães"
            },
            "resposta": "b",
            "explicacao": "Pedro Álvares Cabral chegou ao Brasil em 22 de abril de 1500, marcando o descobrimento oficial pelo Reino de Portugal."
        },
        {
            "pergunta": "2. Em que ano o Brasil declarou sua independência de Portugal?",
            "opcoes": {
                "a": "1808",
                "b": "1822",
                "c": "1840",
                "d": "1889"
            },
            "resposta": "b",
            "explicacao": "Dom Pedro I proclamou a independência em 7 de setembro de 1822, às margens do rio Ipiranga."
        },
        {
            "pergunta": "3. Qual foi o último imperador do Brasil?",
            "opcoes": {
                "a": "Dom Pedro I",
                "b": "Dom João VI",
                "c": "Dom Pedro II",
                "d": "Dom Miguel I"
            },
            "resposta": "c",
            "explicacao": "Dom Pedro II governou de 1840 a 1889, quando foi proclamada a República."
        },
        {
            "pergunta": "4. A Inconfidência Mineira (1789) foi liderada por:",
            "opcoes": {
                "a": "Duque de Caxias",
                "b": "Dom Pedro I",
                "c": "Joaquim José da Silva Xavier (Tiradentes)",
                "d": "José Bonifácio"
            },
            "resposta": "c",
            "explicacao": "Tiradentes foi o principal líder do movimento separatista e seu mártir após a execução em 1792."
        },
        {
            "pergunta": "5. A Lei Áurea, que aboliu a escravidão no Brasil, foi assinada em:",
            "opcoes": {
                "a": "1850",
                "b": "1871",
                "c": "1888",
                "d": "1889"
            },
            "resposta": "c",
            "explicacao": "Assinada pela Princesa Isabel em 13 de maio de 1888, foi a última etapa da abolição da escravatura."
        },
        {
            "pergunta": "6. O que foi a Revolta da Vacina (1904)?",
            "opcoes": {
                "a": "Movimento contra a vacinação obrigatória",
                "b": "Revolta de escravizados por melhores condições",
                "c": "Golpe militar",
                "d": "Movimento separatista"
            },
            "resposta": "a",
            "explicacao": "Foi uma revolta popular no Rio de Janeiro contra a campanha de vacinação obrigatória contra a varíola."
        },
        {
            "pergunta": "7. Quem foi o presidente do Brasil durante a Segunda Guerra Mundial?",
            "opcoes": {
                "a": "Juscelino Kubitschek",
                "b": "Getúlio Vargas",
                "c": "Eurico Gaspar Dutra",
                "d": "Floriano Peixoto"
            },
            "resposta": "b",
            "explicacao": "Getúlio Vargas governou de 1930 a 1945 e novamente de 1951 a 1954. O Brasil entrou na guerra em 1942."
        },
        {
            "pergunta": "8. A construção de Brasília ocorreu durante o governo de:",
            "opcoes": {
                "a": "Jânio Quadros",
                "b": "Juscelino Kubitschek",
                "c": "João Goulart",
                "d": "Castelo Branco"
            },
            "resposta": "b",
            "explicacao": "JK implementou seu plano de desenvolvimento \"50 anos em 5\" e inaugurou Brasília em 1960."
        },
        {
            "pergunta": "9. O período da Ditadura Militar no Brasil durou:",
            "opcoes": {
                "a": "15 anos (1964-1979)",
                "b": "21 anos (1964-1985)",
                "c": "10 anos (1964-1974)",
                "d": "25 anos (1960-1985)"
            },
            "resposta": "b",
            "explicacao": "Iniciado com o golpe de 1964, o regime militar terminou com a eleição indireta de Tancredo Neves em 1985."
        },
        {
            "pergunta": "10. Qual destes foi um importante líder quilombola?",
            "opcoes": {
                "a": "Zumbi dos Palmares",
                "b": "Machado de Assis",
                "c": "José do Patrocínio",
                "d": "André Rebouças"
            },
            "resposta": "a",
            "explicacao": "Zumbi foi o último líder do Quilombo dos Palmares, símbolo da resistência contra a escravidão."
        }
    ]

    for questao in perguntas:
        print(questao["pergunta"])
        for letra, opcao in questao["opcoes"].items():
            print(f"{letra}) {opcao}")
        
        while True:
            resposta = input("\nSua resposta: ").strip().lower()
            if resposta in ['a', 'b', 'c', 'd']:
                break
            print("Por favor, digite a, b, c ou d.")
        
        if resposta == questao["resposta"]:
            print("✓ Correto!")
            score += 1
        else:
            print(f"✗ Errado. A resposta correta era {questao['resposta']}.")
        
        print(f"Explicação: {questao['explicacao']}\n")
        print("-" * 50 + "\n")

    print(f"Quiz concluído! Seu score: {score}/{total_perguntas}")
    if score == total_perguntas:
        print("Parabéns! Perfeito!")
    elif score >= 7:
        print("Ótimo trabalho!")
    elif score >= 5:
        print("Bom esforço! Revise alguns tópicos.")
    else:
        print("Estude mais um pouco e tente novamente!")

# Executar o quiz
if __name__ == "__main__":
    quiz_historia_brasil()