from mapa import mapa_romenia, heuristica_bucareste


def explorar_vizinhos(cidade):
    """Exibe as estradas que saem de uma cidade com custo e heurística de cada vizinho."""
    vizinhos = mapa_romenia.get(cidade, [])
    print("-" * 68)
    print(f"  {'VIZINHO':<16} {'ESTRADA':>10} {'h(vizinho)':>14} {'g + h':>12}")
    print("-" * 68)
    for vizinho, custo in vizinhos:
        h = heuristica_bucareste[vizinho]
        f = custo + h
        print(f"  {vizinho:<16} {custo:>7} km {h:>11} km {f:>9} km")
    print("-" * 68)


def listar_conexoes_mapa():
    """Lista todas as cidades do mapa com quantidade de estradas e heurística."""
    print("-" * 68)
    print(f"  {'CIDADE':<18} {'ESTRADAS':>10} {'h(cidade)':>14} {'VIZINHOS'}")
    print("-" * 68)
    for cidade in mapa_romenia:
        quantidade = len(mapa_romenia[cidade])
        h = heuristica_bucareste[cidade]
        nomes_vizinhos = ", ".join(viz for viz, _ in mapa_romenia[cidade])
        print(f"  {cidade:<18} {quantidade:>10} {h:>11} km   {nomes_vizinhos}")
    print("-" * 68)


def exibir_estatisticas_mapa():
    """Mostra estatísticas gerais sobre as conexões e heurísticas do mapa."""
    total_conexoes = sum(len(v) for v in mapa_romenia.values()) // 2
    mais_conectada = max(mapa_romenia, key=lambda c: len(mapa_romenia[c]))
    menos_conectada = min(mapa_romenia, key=lambda c: len(mapa_romenia[c]))
    mais_distante = max(heuristica_bucareste, key=heuristica_bucareste.get)
    mais_proxima = min(
        (c for c in heuristica_bucareste if c != 'Bucharest'),
        key=lambda c: heuristica_bucareste[c]
    )

    print(f"  Total de estradas únicas    : {total_conexoes}")
    print(f"  Cidade com mais conexões    : {mais_conectada} ({len(mapa_romenia[mais_conectada])} estradas)")
    print(f"  Cidade com menos conexões   : {menos_conectada} ({len(mapa_romenia[menos_conectada])} estrada)")
    print(f"  Mais distante de Bucareste  : {mais_distante} (h = {heuristica_bucareste[mais_distante]} km)")
    print(f"  Mais próxima (exceto meta)  : {mais_proxima} (h = {heuristica_bucareste[mais_proxima]} km)")


if __name__ == "__main__":
    print("=" * 68)
    print(" FASE 1: EXPLORAÇÃO DOS DADOS DO MAPA DA ROMÊNIA ")
    print("=" * 68)

    print("\n" + "=" * 68)
    print(" PASSO 1: TAMANHO DOS DICIONÁRIOS ")
    print("=" * 68)
    print(f"  Quantidade de cidades no mapa : {len(mapa_romenia)}")
    print(f"  Quantidade de valores de h(n) : {len(heuristica_bucareste)}")

    print("\n" + "=" * 68)
    print(" PASSO 2: ESTRUTURA GUARDADA EM UMA CHAVE (ARAD) ")
    print("=" * 68)
    vizinhos_arad = mapa_romenia['Arad']
    print(f"  Vizinhos de Arad : {vizinhos_arad}")
    print(f"  Tipo do valor    : {type(vizinhos_arad)}")
    print(f"  Total de saídas  : {len(vizinhos_arad)} estradas")

    print("\n" + "=" * 68)
    print(" PASSO 3: ANATOMIA DE UMA TUPLA (PRIMEIRA ESTRADA) ")
    print("=" * 68)
    primeira = vizinhos_arad[0]
    print(f"  Primeira estrada que sai de Arad : {primeira}")
    print(f"  Tipo da tupla                    : {type(primeira)}")
    print(f"  Posição [0] -> cidade vizinha    : {primeira[0]}")
    print(f"  Posição [1] -> custo em km       : {primeira[1]} km")

    print("\n" + "=" * 68)
    print(" PASSO 4: ESTRADAS QUE SAEM DE ARAD (DESEMPACOTAMENTO) ")
    print("=" * 68)
    for indice, (vizinho, custo) in enumerate(mapa_romenia['Arad'], start=1):
        print(f"  {indice}. Arad -> {vizinho:<12} = {custo:>3} km")

    mais_perto_estrada = min(vizinhos_arad, key=lambda item: item[1])
    print(f"  Vizinho mais próximo pela estrada: {mais_perto_estrada[0]} ({mais_perto_estrada[1]} km)")

    print("\n" + "=" * 68)
    print(" PASSO 5: NÚMERO DE ESTRADAS E VIZINHOS DE CADA CIDADE ")
    print("=" * 68)
    listar_conexoes_mapa()

    print("\n" + "=" * 68)
    print(" PASSO 6: CONSULTA DE HEURÍSTICA h(n) PARA BUCARESTE ")
    print("=" * 68)
    print(f"  h(Arad) = {heuristica_bucareste['Arad']} km em linha reta até Bucareste")
    print("\n  Para cada vizinho de Arad: custo da estrada, h(vizinho) e soma g + h:")
    explorar_vizinhos('Arad')

    print("\n" + "=" * 68)
    print(" PASSO 7: RESUMO GERAL DO MAPA ")
    print("=" * 68)
    exibir_estatisticas_mapa()

    print("\n" + "=" * 68)
    print("                      FIM DA EXECUÇÃO ")
    print("=" * 68)