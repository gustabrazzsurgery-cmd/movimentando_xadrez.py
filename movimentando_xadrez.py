def movimento_valido_peca(peca, pos_inicial, pos_final):
    linha_i, col_i = pos_inicial
    linha_f, col_f = pos_final

    # Validar movimento conforme a peça
    if peca.lower() == "torre":
        # Torre se move em linha ou coluna reta
        return linha_i == linha_f or col_i == col_f

    elif peca.lower() == "bispo":
        # Bispo se move em diagonal
        return abs(linha_f - linha_i) == abs(col_f - col_i)

    elif peca.lower() == "cavalo":
        # Cavalo se move em L (2x1 ou 1x2)
        dx = abs(linha_f - linha_i)
        dy = abs(col_f - col_i)
        return (dx == 2 and dy == 1) or (dx == 1 and dy == 2)

    elif peca.lower() == "rei":
        # Rei se move uma casa em qualquer direção
        dx = abs(linha_f - linha_i)
        dy = abs(col_f - col_i)
        return dx <= 1 and dy <= 1

    elif peca.lower() == "rainha":
        # Rainha combina movimentos de torre e bispo
        dx = abs(linha_f - linha_i)
        dy = abs(col_f - col_i)
        return (linha_i == linha_f or col_i == col_f) or (dx == dy)

    else:
        return False

def entrada_posicao(nome_posicao):
    while True:
        try:
            linha = int(input(f"Digite a linha {nome_posicao} (1-8): "))
            coluna = int(input(f"Digite a coluna {nome_posicao} (1-8): "))
            if 1 <= linha <= 8 and 1 <= coluna <= 8:
                return (linha, coluna)
            else:
                print("Por favor, digite valores entre 1 e 8.")
        except ValueError:
            print("Entrada inválida, digite números inteiros.")

def main():
    print("Desafio: Movimentando as Peças do Xadrez")
    peca = input("Digite a peça (torre, bispo, cavalo, rei, rainha): ").strip()

    pos_inicial = entrada_posicao("inicial")
    pos_final = entrada_posicao("final")

    if movimento_valido_peca(peca, pos_inicial, pos_final):
        print(f"O movimento da {peca} de {pos_inicial} para {pos_final} é válido!")
    else:
        print(f"O movimento da {peca} de {pos_inicial} para {pos_final} é inválido!")

if __name__ == "__main__":
    main()
