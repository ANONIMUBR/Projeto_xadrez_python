import json
import tabuleiro

ARQUIVO_SAVES = "saves.json"


def painel():
    """Exibe o menu inicial e direciona para a opção escolhida."""
    while True:
        op = menu()
        match op:
            case "1":
                return tabuleiro.criar_tabuleiro(), "b"
            case "2":
                partida = menu_carrega_jogos()
                if partida is not None:
                    return partida
            case "3":
                return "teste", ""
            case "4":
                return "exit", ""
            case _:
                print("Essa opção não existe!")


def menu():
    print(
        "-- ESCOLHA --\n",
        " 1 JOGO NOVO \n",
        " 2 CARREGAR JOGO\n",
        " 3 EXECUTAR TESTES\n",
        " 4 SAIR\n",
        "-------------",
    )
    return input("ESCOLHA: ").strip().lower()


def menu_carrega_jogos():
    """Mostra os saves e retorna a matriz e o turno da partida escolhida."""
    while True:
        saves = retorna_saves()
        tamanho = len(saves)

        print("-- ESCOLHA --")
        for i in range(tamanho):
            print(f'{i} ' + saves[i]["id"])
        print(f"{tamanho} SAIR")

        op = input("ESCOLHA: ").strip().lower()
        try:
            indice = int(op)
        except ValueError:
            print("Essa opção não existe!")
            continue

        if indice == tamanho:
            return "exit", ""
        if 0 <= indice < tamanho:
            partida = saves[indice]
            return partida["matriz_8x8"], partida["turno"]

        print("Essa opção não existe!")


def _normalizar_peca_salva(peca: str) -> str:
    """Converte peças de saves antigos (uma letra) para o padrão de duas letras."""
    if peca == "":
        return ""
    if len(peca) == 2:
        return peca
    if len(peca) != 1 or peca.lower() not in ("t", "c", "b", "q", "k", "p"):
        raise ValueError(f"Peça inválida no arquivo de saves: {peca!r}")

    cor = "p" if peca.isupper() else "b"
    return peca.lower() + cor


def _normalizar_matriz_salva(matriz: list) -> list:
    if not isinstance(matriz, list) or len(matriz) != 8:
        raise ValueError("A matriz salva precisa ter 8 linhas.")

    matriz_normalizada = []
    for linha in matriz:
        if not isinstance(linha, list) or len(linha) != 8:
            raise ValueError("Cada linha da matriz salva precisa ter 8 colunas.")
        matriz_normalizada.append([_normalizar_peca_salva(peca) for peca in linha])
    return matriz_normalizada


def retorna_saves():
    """Lê as partidas salvas e normaliza o formato antigo das peças."""
    try:
        with open(ARQUIVO_SAVES, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        return []

    partidas = dados.get("partidas", [])
    for partida in partidas:
        partida["matriz_8x8"] = _normalizar_matriz_salva(partida["matriz_8x8"])
    return partidas


def salvar_jogo(tabuleiro: list, turno: str, nome: str):
    """Salva a partida atual sem apagar as partidas já existentes."""
    partidas = retorna_saves()
    nova_partida = {
        "id": nome,
        "turno": turno,
        "matriz_8x8": tabuleiro,
    }
    partidas.append(nova_partida)

    with open(ARQUIVO_SAVES, "w", encoding="utf-8") as arquivo:
        json.dump({"partidas": partidas}, arquivo, indent=2, ensure_ascii=False)
