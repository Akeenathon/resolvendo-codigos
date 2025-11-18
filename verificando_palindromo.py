# Verificando se uma palvra é palíndromo


word = input("Digite uma palavra: ").lower()
reversed_word = word[::-1]
if word == reversed_word:
    print(f"A palavra '{word}' é um palíndromo.")
else:
    print(f"A palavra '{word}' não é um palíndromo.")


# Fim do código