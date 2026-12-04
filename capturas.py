import tabuleiro


def mesma_cor(origem: tuple, destino: tuple, tab: list) -> bool:
   """Verifica se as peças nas duas posições pertencem à mesma cor."""
   x1, y1 = origem
   x2, y2 = destino

   peca_origem = tab[x1][y1]
   peca_destino = tab[x2][y2]

   if not peca_origem or not peca_destino:
      return False

   return peca_origem[1] == peca_destino[1]


def captura_permitida(origem: tuple, destino: tuple, tab: list) -> bool:
   """Só permite capturar uma peça adversária que esteja no destino."""
   x1, y1 = origem
   x2, y2 = destino

   if not (
      tabuleiro.posicao_valida(x1, y1)
      and tabuleiro.posicao_valida(x2, y2)
   ):
      return False

   return bool(tab[x2][y2]) and bool(tab[x1][y1]) and not mesma_cor(origem, destino, tab)


def captura_peca(destino: tuple, tab: list) -> None:
   """Remove do tabuleiro a peça que está na posição de destino."""
   x2, y2 = destino
   tab[x2][y2] = ""


def movimento_rei(origem: tuple, destino: tuple, tab: list) -> bool:
   """Move o rei uma casa em qualquer direção."""
   x1, y1 = origem
   x2, y2 = destino

   if not (
      tabuleiro.posicao_valida(x1, y1)
      and tabuleiro.posicao_valida(x2, y2)
   ):
      return False

   if not tab[x1][y1] or max(abs(x2 - x1), abs(y2 - y1)) != 1:
      return False

   if tab[x2][y2]:
      if not captura_permitida(origem, destino, tab):
         return False
      captura_peca(destino, tab)

   return tabuleiro.mover_peca(origem, destino, tab)


def movimento_cavalo(origem: tuple, destino: tuple, tab: list) -> bool:
   """Move o cavalo em L. O cavalo pode saltar sobre outras peças."""
   x1, y1 = origem
   x2, y2 = destino

   if not (
      tabuleiro.posicao_valida(x1, y1)
      and tabuleiro.posicao_valida(x2, y2)
   ):
      return False

   if not tab[x1][y1] or (abs(x2 - x1), abs(y2 - y1)) not in [(1, 2), (2, 1)]:
      return False

   if tab[x2][y2]:
      if not captura_permitida(origem, destino, tab):
         return False
      captura_peca(destino, tab)

   return tabuleiro.mover_peca(origem, destino, tab)
