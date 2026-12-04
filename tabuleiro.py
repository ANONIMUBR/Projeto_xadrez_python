def criar_tabuleiro() -> list:
   """Cria a matriz 8x8 com a posição inicial das peças.

   Cada peça é representada por duas letras:
   primeira letra: tipo da peça (t, c, b, q, k, p)
   segunda letra: cor (p = pretas, b = brancas)
   """
   return [
      ["tp", "cp", "bp", "qp", "kp", "bp", "cp", "tp"],
      ["pp", "pp", "pp", "pp", "pp", "pp", "pp", "pp"],
      ["", "", "", "", "", "", "", ""],
      ["", "", "", "", "", "", "", ""],
      ["", "", "", "", "", "", "", ""],
      ["", "", "", "", "", "", "", ""],
      ["pb", "pb", "pb", "pb", "pb", "pb", "pb", "pb"],
      ["tb", "cb", "bb", "qb", "kb", "bb", "cb", "tb"],
   ]


def mostrar_tabuleiro(tabuleiro: list) -> bool:
   """Mostra o tabuleiro no terminal."""
   pecas = {
      "tp": "♜ ",
      "cp": "♞ ",
      "bp": "♝ ",
      "qp": "♛ ",
      "kp": "♚ ",
      "pp": "♟ ",
      "tb": "♖ ",
      "cb": "♘ ",
      "bb": "♗ ",
      "qb": "♕ ",
      "kb": "♔ ",
      "pb": "♙ ",
      "e_preto": "██", "e_branco": "░░",
   }

   print("   1 2 3 4 5 6 7 8\n --------------------")
   for i in range(8):
      linha = ""
      for j in range(8):
         peca = tabuleiro[i][j]
         if peca:
               linha += pecas[peca]
         else:
               linha += pecas["e_branco"] if (i + j) % 2 == 0 else pecas["e_preto"]
      print(f"{i + 1}|{linha}")
   return True


def posicao_valida(linha_escolhida: int, coluna_escolhida: int) -> bool:
   """Verifica se linha e coluna são índices válidos da matriz (0 a 7)."""
   return (
      isinstance(linha_escolhida, int)
      and isinstance(coluna_escolhida, int)
      and 0 <= linha_escolhida <= 7
      and 0 <= coluna_escolhida <= 7
   )


def mover_peca(origem: tuple, destino: tuple, tabuleiro: list) -> bool:
   """Move a peça da origem para o destino, alterando a própria matriz."""
   linha_origem, coluna_origem = origem
   linha_destino, coluna_destino = destino

   if not (
      posicao_valida(linha_origem, coluna_origem)
      and posicao_valida(linha_destino, coluna_destino)
   ):
      return False

   if origem == destino or not tabuleiro[linha_origem][coluna_origem]:
      return False

   peca = tabuleiro[linha_origem][coluna_origem]
   tabuleiro[linha_destino][coluna_destino] = peca
   tabuleiro[linha_origem][coluna_origem] = ""
   return True