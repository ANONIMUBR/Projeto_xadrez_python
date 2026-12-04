import tabuleiro
import capturas
import pecas_linha


def movimento_peao(origem: tuple, destino: tuple, tab: list) -> bool:
    """Move o peão uma ou duas casas para frente ou captura na diagonal."""
    x1, y1 = origem
    x2, y2 = destino

    if not (
        tabuleiro.posicao_valida(x1, y1)
        and tabuleiro.posicao_valida(x2, y2)
    ):
        return False

    peca_origem = tab[x1][y1]
    if not peca_origem:
        return False

    cor = peca_origem[1]
    direcao = 1 if cor == "p" else -1
    linha_inicial = 1 if cor == "p" else 6
    deslocamento_linha = x2 - x1
    deslocamento_coluna = abs(y2 - y1)
    alvo = tab[x2][y2]

    # Movimento para frente: a casa de destino precisa estar vazia.
    if deslocamento_coluna == 0 and not alvo:
        if deslocamento_linha == direcao:
            return tabuleiro.mover_peca(origem, destino, tab)

        if (
            deslocamento_linha == 2 * direcao
            and x1 == linha_inicial
            and pecas_linha.caminho_livre(origem, destino, tab)
        ):
            return tabuleiro.mover_peca(origem, destino, tab)

    # Captura diagonal: uma casa para frente e uma coluna ao lado.
    elif (
        deslocamento_coluna == 1
        and deslocamento_linha == direcao
        and alvo
        and capturas.captura_permitida(origem, destino, tab)
    ):
        capturas.captura_peca(destino, tab)
        return tabuleiro.mover_peca(origem, destino, tab)

    return False


def controlar_turno(origem: tuple, tab: list, turno: str) -> bool:
    """Verifica se a peça escolhida pertence ao jogador da vez."""
    x1, y1 = origem

    if turno not in ("b", "p") or not tabuleiro.posicao_valida(x1, y1):
        return False

    peca = tab[x1][y1]
    return bool(peca) and len(peca) == 2 and peca[1] == turno


def trocar_turno(turno: str) -> str:
    """Alterna entre o turno das brancas e o das pretas."""
    return "b" if turno == "p" else "p"
