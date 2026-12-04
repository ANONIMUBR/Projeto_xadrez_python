import capturas as cp
import peao as pe
import pecas_linha as pl
import tabuleiro as tb


# TESTES tabuleiro.py
def teste_criar_tabuleiro():
    tab = tb.criar_tabuleiro()
    assert len(tab) == 8
    assert all(len(linha) == 8 for linha in tab)
    assert tab[0][0] == "tp"
    assert tab[7][4] == "kb"
    print("def criar_tabuleiro() OK!")


def teste_mostrar_tabuleiro():
    tab = tb.criar_tabuleiro()
    assert tb.mostrar_tabuleiro(tab) is True
    print("def mostrar_tabuleiro() OK!")


def teste_posicao_valida():
    assert tb.posicao_valida(0, 0)
    assert tb.posicao_valida(7, 7)
    assert not tb.posicao_valida(-1, 0)
    assert not tb.posicao_valida(0, 8)
    print("def posicao_valida() OK!")


def teste_mover_peca():
    tab = tb.criar_tabuleiro()
    peca_inicial = tab[6][0]
    assert tb.mover_peca((6, 0), (4, 0), tab) is True
    assert tab[4][0] == peca_inicial
    assert tab[6][0] == ""
    print("def mover_peca() OK!")


# TESTES capturas.py
def teste_mesma_cor():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[0][0] = "tb"
    tab[0][1] = "qb"
    tab[0][2] = "tp"
    assert cp.mesma_cor((0, 0), (0, 1), tab) is True
    assert cp.mesma_cor((0, 0), (0, 2), tab) is False
    assert cp.mesma_cor((0, 0), (0, 3), tab) is False
    print("def mesma_cor() OK!")


def teste_captura_permitida():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[0][0] = "tb"
    tab[1][1] = "tp"
    tab[1][2] = "pb"
    assert cp.captura_permitida((0, 0), (1, 1), tab) is True
    assert cp.captura_permitida((0, 0), (1, 2), tab) is False
    assert cp.captura_permitida((0, 0), (2, 2), tab) is False
    print("def captura_permitida() OK!")


def teste_captura_peca():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[4][4] = "tp"
    cp.captura_peca((4, 4), tab)
    assert tab[4][4] == ""
    print("def captura_peca() OK!")


def teste_movimento_rei():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[3][3] = "kb"
    assert cp.movimento_rei((3, 3), (4, 4), tab) is True
    assert tab[4][4] == "kb"
    assert tab[3][3] == ""
    assert cp.movimento_rei((4, 4), (6, 4), tab) is False
    print("def movimento_rei() OK!")


def teste_movimento_cavalo():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[0][1] = "cb"
    tab[2][2] = "tp"
    tab[1][1] = "pp"  # O cavalo pode saltar sobre esta peça.
    assert cp.movimento_cavalo((0, 1), (2, 2), tab) is True
    assert tab[2][2] == "cb"
    assert tab[0][1] == ""
    assert cp.movimento_cavalo((2, 2), (3, 3), tab) is False
    print("def movimento_cavalo() OK!")


# TESTES peao.py
def teste_movimento_peao():
    tab = tb.criar_tabuleiro()

    assert pe.movimento_peao((6, 0), (4, 0), tab) is True
    assert tab[4][0] == "pb"
    assert tab[6][0] == ""
    assert pe.movimento_peao((6, 1), (3, 1), tab) is False

    tab[3][1] = "tp"
    assert pe.movimento_peao((4, 0), (3, 1), tab) is True
    assert tab[3][1] == "pb"
    assert tab[4][0] == ""
    print("def movimento_peao() OK!")


def teste_controlar_turno():
    tab = tb.criar_tabuleiro()
    assert pe.controlar_turno((1, 0), tab, "p") is True
    assert pe.controlar_turno((1, 0), tab, "b") is False
    assert pe.controlar_turno((6, 0), tab, "b") is True
    assert pe.controlar_turno((3, 3), tab, "p") is False
    assert pe.controlar_turno((-1, 0), tab, "p") is False
    print("def controlar_turno() OK!")


def teste_trocar_turno():
    assert pe.trocar_turno("p") == "b"
    assert pe.trocar_turno("b") == "p"
    print("def trocar_turno() OK!")


# TESTES pecas_linha.py
def teste_caminho_livre():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[0][0] = "tb"
    assert pl.caminho_livre((0, 0), (0, 4), tab) is True
    tab[0][2] = "pp"
    assert pl.caminho_livre((0, 0), (0, 4), tab) is False
    print("def caminho_livre() OK!")


def teste_movimento_torre():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[0][0] = "tb"
    assert pl.movimento_torre((0, 0), (4, 0), tab) is True
    assert tab[4][0] == "tb"
    assert tab[0][0] == ""
    assert pl.movimento_torre((4, 0), (5, 1), tab) is False
    print("def movimento_torre() OK!")


def teste_movimento_bispo():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[2][2] = "bb"
    assert pl.movimento_bispo((2, 2), (5, 5), tab) is True
    assert tab[5][5] == "bb"
    assert tab[2][2] == ""
    assert pl.movimento_bispo((5, 5), (5, 7), tab) is False
    print("def movimento_bispo() OK!")


def teste_movimento_dama():
    tab = [["" for _ in range(8)] for _ in range(8)]
    tab[3][3] = "qb"
    assert pl.movimento_dama((3, 3), (6, 6), tab) is True
    assert tab[6][6] == "qb"
    assert pl.movimento_dama((6, 6), (6, 1), tab) is True
    assert tab[6][1] == "qb"
    assert tab[6][6] == ""
    print("def movimento_dama() OK!")


def executar_teste():
    teste_criar_tabuleiro()
    teste_mostrar_tabuleiro()
    teste_posicao_valida()
    teste_mover_peca()

    teste_movimento_rei()
    teste_movimento_cavalo()
    teste_mesma_cor()
    teste_captura_permitida()
    teste_captura_peca()

    teste_movimento_torre()
    teste_movimento_bispo()
    teste_movimento_dama()
    teste_caminho_livre()

    teste_movimento_peao()
    teste_trocar_turno()
    teste_controlar_turno()


if __name__ == "__main__":
    executar_teste()
