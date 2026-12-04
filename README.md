# XADREZ COM PYTHON

*Projeto desenvolvido em Python para avaliação na disciplina de Lógica e Algoritmo de Programação.*

---

## 1.0 ESTRUTURA E FUNCIONAMENTO

### 1.1 ESTRUTURA DE ARQUIVOS

```
xadrez/
│
├── main.py
├── menu.py
├── tabuleiro.py
├── pecas_linha.py
├── capturas.py
├── peao.py
├── testes.py
├── saves.json
├── README.md
└── relatorio.pdf
```

### 1.2 CONVENÇÕES DO PROJETO

| Item | Convenção |
| --- | --- |
| Tabuleiro | Matriz 8x8 (`list` de `list`). Casa vazia = `""` |
| Coordenadas | O jogador informa `(linha, coluna)` de 1 a 8. O `main.py` subtrai 1 de cada coordenada antes de chamar as funções; os módulos trabalham com índices de 0 a 7 (`tab[linha][coluna]`) |
| Representação das peças | Cada peça é representada por duas letras minúsculas: a primeira indica o tipo (`t`, `c`, `b`, `q`, `k`, `p`) e a segunda indica a cor (`p` = pretas, `b` = brancas) |
| Peças pretas | Códigos terminados em `p` (por exemplo, `tp`, `cp`, `bp`, `qp`, `kp`, `pp`), posicionados inicialmente nas linhas 1 e 2 do tabuleiro (índices 0 e 1) |
| Peças brancas | Códigos terminados em `b` (por exemplo, `tb`, `cb`, `bb`, `qb`, `kb`, `pb`), posicionados inicialmente nas linhas 7 e 8 do tabuleiro (índices 6 e 7) |
| Turno | `"b"` = brancas, `"p"` = pretas. As brancas começam |
| Legenda das peças | `t` torre, `c` cavalo, `b` bispo, `q` dama, `k` rei, `p` peão. A segunda letra do código identifica a cor |

### 1.3 RESPONSABILIDADE DE CADA ARQUIVO

#### main.py

Script de entrada e loop principal do jogo. Não define funções reutilizáveis além de `limpar_tela`, por isso é descrito por blocos de execução.

| Elemento / Bloco | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def limpar_tela()` | Limpa o terminal usando `cls` no Windows ou `clear` em sistemas Unix-like | Nenhum | None (efeito colateral no console) |
| Inicialização de estado | Chama `menu.painel()`, que retorna o tabuleiro e o turno (jogo novo ou carregado). Se o retorno for `("exit", "")`, encerra o programa; se for `("teste", "")`, executa `testes.executar_teste()` e encerra. Define também `mensagem = ""` | Escolha do usuário no menu | `matriz_tabuleiro`, `turno`, `mensagem` em memória |
| Loop principal (`while True`) | Renderiza o tabuleiro e o turno, exibe mensagens pendentes, lê as coordenadas de origem e destino, valida posição e turno, seleciona a função de movimento conforme a primeira letra do código da peça e alterna o turno quando o movimento é válido | Entradas via `input()` (`x1`, `y1`, `x2`, `y2`, convertidos para `int`) | Atualização contínua da tela, de `matriz_tabuleiro` e de `turno` |
| Pausa / salvamento | Se qualquer coordenada digitada for `100`, exibe a opção de voltar ao jogo ou salvar. Se a escolha for `2`, salva a partida com o nome informado e encerra o loop; qualquer outra escolha retorna ao jogo | Coordenada `100` e escolha do usuário | Nova partida acrescentada ao `saves.json` quando a opção `2` é escolhida |

#### menu.py

Menu inicial, carregamento e salvamento de partidas.

| Funções e métodos | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def painel()` | Exibe o menu e trata a opção escolhida: jogo novo, carregar jogo, executar testes ou sair | Nenhum (lê `input()` via `menu()`) | tuple `(tabuleiro, turno)`; ou `("exit", "")`, ou `("teste", "")` |
| `def menu()` | Imprime as opções do menu e lê a escolha | Nenhum | str (opção digitada, sem espaços e em minúsculas) |
| `def menu_carrega_jogos()` | Lista as partidas salvas, permite selecionar uma delas ou sair | Nenhum (lê `input()`) | tuple `(matriz_8x8, turno)` da partida; ou `("exit", "")` se escolher sair |
| `def retorna_saves()` | Lê `saves.json`, devolve a lista de partidas e converte peças do formato antigo de uma letra para o formato atual de duas letras | Nenhum | list de dicionários (`id`, `turno`, `matriz_8x8`); retorna lista vazia se o arquivo não existir |
| `def salvar_jogo(tabuleiro: list, turno: str, nome: str)` | Acrescenta a partida atual às partidas existentes e grava o resultado em `saves.json` | tabuleiro: list, turno: str, nome: str | None (altera ou cria o arquivo `saves.json`) |

#### tabuleiro.py

| Funções e métodos | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def criar_tabuleiro() -> list` | Cria a estrutura de dados do tabuleiro com as peças no formato de duas letras | Nenhum | list (matriz 8x8 com a posição inicial das peças) |
| `def mostrar_tabuleiro(tabuleiro: list) -> bool` | Imprime a forma visual do tabuleiro com símbolos Unicode e coordenadas de 1 a 8 | tabuleiro: list | bool (sempre `True`; a saída principal é impressa no console) |
| `def posicao_valida(linha_escolhida: int, coluna_escolhida: int) -> bool` | Valida se a linha e a coluna, já convertidas pelo `main.py`, estão entre 0 e 7 | linha_escolhida: int, coluna_escolhida: int | bool (`True` se ambas estiverem entre 0 e 7, `False` caso contrário) |
| `def mover_peca(origem: tuple, destino: tuple, tabuleiro: list) -> bool` | Move a peça da origem para o destino e esvazia a origem. Também verifica se as posições são válidas, se a origem contém uma peça e se origem e destino são diferentes | origem: tuple, destino: tuple, tabuleiro: list | bool (`True` se moveu a peça, `False` se a movimentação básica não puder ser realizada) |

#### pecas_linha.py

Peças que se movem em linha (torre, bispo e dama). Cada função valida o movimento, verifica se o caminho está livre, executa a captura quando o destino está ocupado por peça adversária e move a peça.

| Funções e métodos | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def movimento_torre(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move a torre na horizontal ou vertical | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi executado, `False` caso contrário) |
| `def movimento_bispo(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move o bispo na diagonal | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi executado, `False` caso contrário) |
| `def movimento_dama(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move a dama na horizontal, vertical ou diagonal | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi executado, `False` caso contrário) |
| `def caminho_livre(origem: tuple, destino: tuple, tab: list) -> bool` | Verifica se as casas entre origem e destino (exclusive) estão vazias e se as posições estão alinhadas na horizontal, vertical ou diagonal | origem: tuple, destino: tuple, tab: list | bool (`True` se o caminho está livre e alinhado, `False` se houver bloqueio ou alinhamento inválido) |

#### capturas.py

Peças de movimento curto (rei e cavalo) e funções de captura usadas pelas demais peças.

| Funções e métodos | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def movimento_rei(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move o rei uma casa em qualquer direção | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi realizado, `False` caso contrário) |
| `def movimento_cavalo(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move o cavalo em L; o cavalo pode saltar sobre outras peças | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi realizado, `False` caso contrário) |
| `def mesma_cor(origem: tuple, destino: tuple, tab: list) -> bool` | Verifica se as peças que ocupam as posições de origem e destino são da mesma cor. Retorna `False` se uma das posições estiver vazia | origem: tuple, destino: tuple, tab: list | bool (`True` se forem da mesma cor, `False` caso contrário) |
| `def captura_permitida(origem: tuple, destino: tuple, tab: list) -> bool` | Verifica se existem peças na origem e no destino e se elas são de cores diferentes | origem: tuple, destino: tuple, tab: list | bool (`True` se a captura for permitida, `False` caso contrário) |
| `def captura_peca(destino: tuple, tab: list) -> None` | Remove a peça que está na posição de destino, atribuindo `""` à casa | destino: tuple, tab: list | None (altera a matriz diretamente) |

#### peao.py

Movimento do peão e funções de controle do jogo (validação de turno e alternância de turnos).

| Funções e métodos | Funcionalidades | Input | Output |
| --- | --- | --- | --- |
| `def movimento_peao(origem: tuple, destino: tuple, tab: list) -> bool` | Valida e move o peão: uma casa à frente, duas casas a partir da linha inicial se o caminho estiver livre ou uma casa na diagonal para capturar uma peça adversária | origem: tuple, destino: tuple, tab: list | bool (`True` se o movimento foi realizado, `False` caso contrário) |
| `def controlar_turno(origem: tuple, tab: list, turno: str) -> bool` | Verifica se existe uma peça na origem e se ela pertence ao jogador do turno atual (`"b"` ou `"p"`) | origem: tuple, tab: list, turno: str | bool (`True` se a peça for do turno atual, `False` caso contrário) |
| `def trocar_turno(turno: str) -> str` | Alterna o turno entre brancas e pretas | turno: str | str (`"b"` ou `"p"`) |

#### saves.json

Arquivo de persistência das partidas salvas. Estrutura:

```json
{
  "partidas": [
    {
      "id": "nome_da_partida",
      "turno": "b",
      "matriz_8x8": [
        ["tp", "cp", "bp", "qp", "kp", "bp", "cp", "tp"],
        ["pp", "pp", "pp", "pp", "pp", "pp", "pp", "pp"],
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
        ["pb", "pb", "pb", "pb", "pb", "pb", "pb", "pb"],
        ["tb", "cb", "bb", "qb", "kb", "bb", "cb", "tb"]
      ]
    }
  ]
}
```

| Campo | Descrição |
| --- | --- |
| `partidas` | Lista de partidas salvas |
| `id` | Nome dado pelo jogador ao salvar |
| `turno` | De quem é a vez (`"b"` ou `"p"`) |
| `matriz_8x8` | Estado do tabuleiro no momento do salvamento; cada peça usa o código de duas letras (`tipo` + `cor`) |

Se `saves.json` não existir, `retorna_saves()` devolve uma lista vazia. O primeiro salvamento cria o arquivo. O carregamento também aceita peças no formato antigo de uma letra (maiúsculas para pretas e minúsculas para brancas), convertendo-as para o formato atual de duas letras.

#### testes.py

Testes dos módulos (`tabuleiro`, `capturas`, `pecas_linha`, `peao`), organizados em funções independentes e baseados em `assert`, no modelo:

```py
def teste_funcao(x, y):
    assert funcao(x, y)
    [...]
    assert funcao(x, y)
    print('def funcao OK!')
```

A função `executar_teste()` roda todos os testes em sequência. Ela é chamada pela opção **3 - EXECUTAR TESTES** do menu. O arquivo também chama `executar_teste()` quando executado diretamente com `python testes.py`.

#### README.md e relatorio.pdf

Documentação e relatório do projeto.

### 1.4 FLUXO DE EXECUÇÃO

1. `main.py` chama `menu.painel()` e o usuário escolhe: jogo novo, carregar jogo, executar testes ou sair.
2. O loop principal desenha o tabuleiro e mostra de quem é o turno.
3. O jogador informa a linha e a coluna da peça e do destino, usando valores de 1 a 8. O `main.py` subtrai 1 de cada valor antes de acessar a matriz. Para abrir a pausa, o jogador digita `100` em qualquer uma das quatro coordenadas.
4. As validações ocorrem em ordem: posição válida (`tabuleiro.posicao_valida`), peça pertencente ao turno (`peao.controlar_turno`) e movimento válido. A função de movimento é selecionada pelo primeiro caractere do código da peça: torre, bispo e dama em `pecas_linha`; rei e cavalo em `capturas`; peão em `peao`.
5. Se o movimento for válido, o turno é trocado (`peao.trocar_turno`). Caso contrário, a mensagem `"Movimento inválido!"` é exibida e o mesmo jogador joga novamente.

### 1.5 LIMITAÇÕES CONHECIDAS

O projeto implementa os movimentos básicos e as capturas das peças, mas **não** implementa: xeque e xeque-mate, roque, *en passant* e promoção do peão. Também não verifica se o rei está ou ficará em xeque após um movimento.

---

## 2.0 BIBLIOTECAS E CONFIGURAÇÕES

| Biblioteca | Uso |
| --- | --- |
| `os` | Limpar a tela do terminal (nativa) |
| `json` | Ler e gravar `saves.json` (nativa) |

Os demais imports são módulos do próprio projeto. Não há dependências externas.

**Python exigido:** 3.10 ou superior (o projeto usa `match/case`).

## 3.0 COMO EXECUTAR

1. Instale o Python 3.10 ou superior.
2. Abra o terminal na pasta do projeto:

```bash
cd XADREZ
```

3. Execute o jogo:

```bash
python main.py
```

4. No menu, escolha uma opção:

| Opção | Ação |
| --- | --- |
| `1` | Jogo novo |
| `2` | Carregar jogo salvo |
| `3` | Executar testes |
| `4` | Sair |

5. Durante a partida, digite a linha e a coluna da peça e do destino (valores de 1 a 8). Para abrir a pausa e salvar, digite `100` em qualquer coordenada. Na pausa, escolha `2` para salvar e encerrar a partida; qualquer outra entrada retorna ao jogo.

> Para ver corretamente os símbolos das peças, use um terminal com suporte a Unicode.
