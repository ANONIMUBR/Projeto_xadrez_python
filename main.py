import tabuleiro
import pecas_linha
import capturas
import peao
import menu as mn
import os
import testes


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


matriz_tabuleiro, turno = mn.painel()
if matriz_tabuleiro == "exit":
    exit()
if matriz_tabuleiro == "teste":
    testes.executar_teste()
    exit()

limpar_tela()
mensagem = ""

while True:
    limpar_tela()
    tabuleiro.mostrar_tabuleiro(matriz_tabuleiro)
    print(f"\nTurno: {'BRANCAS' if turno == 'b' else 'PRETAS'}")

    if mensagem:
        print(mensagem)
        mensagem = ""

    x1 = int(input("SUA PEÇA(X): "))
    y1 = int(input("SUA PEÇA(Y): "))
    x2 = int(input("DESTINO(X): "))
    y2 = int(input("DESTINO(Y): "))

    if 100 in (x1, y1, x2, y2):
        print("* VOLTA AO JOGO | 2 SALVAR")
        if input("ESCOLHA: ") == "2":
            mn.salvar_jogo(
                tabuleiro=matriz_tabuleiro,
                turno=turno,
                nome=input("Nome: "),
            )
            limpar_tela()
            break
        else:
            continue

    x1 -= 1
    y1 -= 1
    x2 -= 1
    y2 -= 1

    if not (tabuleiro.posicao_valida(x1, y1) and tabuleiro.posicao_valida(x2, y2)):
        mensagem = "Posição inválida."
        continue

    if not peao.controlar_turno((x1, y1), matriz_tabuleiro, turno):
        mensagem = "Essa peça não é sua."
        continue

    movimentos = {
        "t": pecas_linha.movimento_torre,
        "c": capturas.movimento_cavalo,
        "b": pecas_linha.movimento_bispo,
        "q": pecas_linha.movimento_dama,
        "k": capturas.movimento_rei,
        "p": peao.movimento_peao,
    }

    peca = matriz_tabuleiro[x1][y1][0]
    if movimentos[peca]((x1, y1), (x2, y2), matriz_tabuleiro):
        turno = peao.trocar_turno(turno)
    else:
        mensagem = "Movimento inválido!"
