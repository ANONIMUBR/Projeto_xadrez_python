import tabuleiro
import capturas


def movimento_torre(origem: tuple, destino: tuple, tab: list) -> bool:
    """Move a torre na horizontal ou na vertical."""
    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    delta_linha = abs(linha_destino - linha_origem)
    delta_coluna = abs(coluna_destino - coluna_origem)

    if not (
        tabuleiro.posicao_valida(linha_origem, coluna_origem)
        and tabuleiro.posicao_valida(linha_destino, coluna_destino)
        and ((delta_linha == 0 and delta_coluna > 0)
             or (delta_coluna == 0 and delta_linha > 0))
        and caminho_livre(origem, destino, tab)
    ):
        return False

    if tab[linha_destino][coluna_destino]:
        if not capturas.captura_permitida(origem, destino, tab):
            return False
        capturas.captura_peca(destino, tab)

    return tabuleiro.mover_peca(origem, destino, tab)


def movimento_bispo(origem: tuple, destino: tuple, tab: list) -> bool:
    """Move o bispo na diagonal."""
    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    delta_linha = abs(linha_destino - linha_origem)
    delta_coluna = abs(coluna_destino - coluna_origem)

    if not (
        tabuleiro.posicao_valida(linha_origem, coluna_origem)
        and tabuleiro.posicao_valida(linha_destino, coluna_destino)
        and delta_linha == delta_coluna
        and delta_linha > 0
        and caminho_livre(origem, destino, tab)
    ):
        return False

    if tab[linha_destino][coluna_destino]:
        if not capturas.captura_permitida(origem, destino, tab):
            return False
        capturas.captura_peca(destino, tab)

    return tabuleiro.mover_peca(origem, destino, tab)


def movimento_dama(origem: tuple, destino: tuple, tab: list) -> bool:
    """Move a dama na horizontal, vertical ou diagonal."""
    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    delta_linha = abs(linha_destino - linha_origem)
    delta_coluna = abs(coluna_destino - coluna_origem)

    movimento_horizontal = delta_linha == 0 and delta_coluna > 0
    movimento_vertical = delta_coluna == 0 and delta_linha > 0
    movimento_diagonal = delta_linha == delta_coluna and delta_linha > 0

    if not (
        tabuleiro.posicao_valida(linha_origem, coluna_origem)
        and tabuleiro.posicao_valida(linha_destino, coluna_destino)
        and (movimento_horizontal or movimento_vertical or movimento_diagonal)
        and caminho_livre(origem, destino, tab)
    ):
        return False

    if tab[linha_destino][coluna_destino]:
        if not capturas.captura_permitida(origem, destino, tab):
            return False
        capturas.captura_peca(destino, tab)

    return tabuleiro.mover_peca(origem, destino, tab)


def caminho_livre(origem: tuple, destino: tuple, tab: list) -> bool:
    """Verifica se não existem peças entre a origem e o destino."""
    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    if not (
        tabuleiro.posicao_valida(linha_origem, coluna_origem)
        and tabuleiro.posicao_valida(linha_destino, coluna_destino)
    ):
        return False

    if origem == destino:
        return False

    delta_linha = linha_destino - linha_origem
    delta_coluna = coluna_destino - coluna_origem

    alinhamento_valido = (
        delta_linha == 0
        or delta_coluna == 0
        or abs(delta_linha) == abs(delta_coluna)
    )
    if not alinhamento_valido:
        return False

    passo_linha = (delta_linha > 0) - (delta_linha < 0)
    passo_coluna = (delta_coluna > 0) - (delta_coluna < 0)

    linha = linha_origem + passo_linha
    coluna = coluna_origem + passo_coluna

    while (linha, coluna) != destino:
        if tab[linha][coluna] != "":
            return False
        linha += passo_linha
        coluna += passo_coluna

    return True
