from mapa import mapa_romenia, heuristica_bucareste


def resumo_fronteira(fronteira):
    """Mostra as cidades da fronteira e seus valores de f."""
    return ', '.join(f'{cidade}({f})' for f, _, cidade, _ in fronteira)


def detalhar_trechos(caminho, grafo):
    """Retorna os trechos (origem, destino, distancia) percorridos no caminho."""
    trechos = []
    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]
        for vizinho, distancia in grafo.get(origem, []):
            if vizinho == destino:
                trechos.append((origem, destino, distancia))
                break
    return trechos


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """
    Devolve caminho, custo e quantidade de iterações.

    Cada nó da fronteira possui:
    (f, g, cidade, caminho)
    """
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f"\n  Iniciando busca A*: {inicio} -> {objetivo}")
        print("-" * 72)

    while fronteira:
        iteracao = iteracao + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            h_atual = heuristica[cidade_atual]
            print(f"  [Iteração {iteracao:>2}] Expandindo: {cidade_atual:<15} | "
                  f"f={f_atual:>3} (g={g_atual:>3} + h={h_atual:>3})")

        if cidade_atual == objetivo:
            if mostrar:
                print("-" * 72)
                print(f"  Objetivo '{objetivo}' alcançado na iteração {iteracao}!")
            return caminho, g_atual, iteracao

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            fila_txt = resumo_fronteira(fronteira) if fronteira else "[vazia]"
            print(f"                  Fronteira ({len(fronteira)}): {fila_txt}")

    return None, float('inf'), iteracao


def exibir_resultado_busca(titulo, caminho, custo, iteracoes, grafo, heuristica):
    """Exibe de forma organizada o resultado de uma execução da busca A*."""
    print(f"\n  [{titulo}]")
    if caminho:
        print(f"    Caminho      : {' -> '.join(caminho)}")
        print(f"    Custo total  : {custo} km ({len(caminho) - 1} trechos)")
        print(f"    Heurística h0: {heuristica[caminho[0]]} km")
        print(f"    Iterações    : {iteracoes}")
        print("    Etapas       :")
        acumulado = 0
        for idx, (cid_a, cid_b, dist) in enumerate(detalhar_trechos(caminho, grafo), start=1):
            acumulado += dist
            print(f"      {idx}. {cid_a:<15} -> {cid_b:<15} | +{dist:>3} km (Total: {acumulado:>3} km)")
    else:
        print(f"    Não foi possível encontrar um caminho (iterações: {iteracoes}).")


h_zero = {c: 0 for c in mapa_romenia}


if __name__ == "__main__":
    print("=" * 72)
    print(" DESAFIO 1: A* COM HEURÍSTICA ORIGINAL VS. HEURÍSTICA ZERO (DIJKSTRA) ")
    print("=" * 72)

    caminho, custo, iteracoes = busca_a_estrela(
        'Arad', 'Bucharest', mapa_romenia, heuristica_bucareste
    )

    exibir_resultado_busca(
        "Resultado com heurística original",
        caminho, custo, iteracoes, mapa_romenia, heuristica_bucareste
    )

    caminho_zero, custo_zero, iteracoes_zero = busca_a_estrela(
        'Arad', 'Bucharest', mapa_romenia, h_zero, mostrar=False
    )

    exibir_resultado_busca(
        "Resultado com heurística zero",
        caminho_zero, custo_zero, iteracoes_zero, mapa_romenia, h_zero
    )

    trechos_orig = len(caminho) - 1 if caminho else 0
    trechos_zero = len(caminho_zero) - 1 if caminho_zero else 0

    print("\n" + "-" * 72)
    print(" COMPARATIVO DE DESEMPENHO (ARAD -> BUCHAREST) ")
    print("-" * 72)
    print(f"  {'MÉTRICA':<24} | {'HEURÍSTICA ORIGINAL':>20} | {'HEURÍSTICA ZERO':>18}")
    print("-" * 72)
    print(f"  {'Custo total (km)':<24} | {custo:>20} | {custo_zero:>18}")
    print(f"  {'Trechos percorridos':<24} | {trechos_orig:>20} | {trechos_zero:>18}")
    print(f"  {'Iterações executadas':<24} | {iteracoes:>20} | {iteracoes_zero:>18}")
    print("-" * 72)

    economia_iter = iteracoes_zero - iteracoes
    if iteracoes_zero > 0:
        percentual = (economia_iter / iteracoes_zero) * 100
        print(f"  Economia com heurística  : {economia_iter} iteração(ões) a menos ({percentual:.1f}% de redução)")
    if custo == custo_zero:
        print("  Otimalidade preservada   : ambas encontraram o mesmo custo mínimo.")

    print("\n" + "=" * 72)
    print(" DESAFIO 2: TESTANDO OUTRAS CIDADES COMO ORIGEM ")
    print("=" * 72)

    resumo_origens = []
    for origem in ['Lugoj', 'Mehadia', 'Eforie']:
        caminho_orig, custo_orig, iter_orig = busca_a_estrela(
            origem, 'Bucharest', mapa_romenia,
            heuristica_bucareste, mostrar=False
        )
        exibir_resultado_busca(
            f"Origem: {origem} -> Bucharest",
            caminho_orig, custo_orig, iter_orig, mapa_romenia, heuristica_bucareste
        )
        resumo_origens.append((origem, caminho_orig, custo_orig, iter_orig))

    print("\n" + "-" * 72)
    print(" QUADRO RESUMO DAS OUTRAS ORIGENS ")
    print("-" * 72)
    print(f"  {'ORIGEM':<12} | {'h0 (km)':>8} | {'CUSTO':>8} | {'TRECHOS':>7} | {'ITER.':>6} | {'ROTA'}")
    print("-" * 72)
    for origem, cam, cst, it in resumo_origens:
        h0 = heuristica_bucareste[origem]
        trechos = len(cam) - 1 if cam else 0
        rota_txt = " -> ".join(cam) if cam else "Sem rota"
        cst_txt = f"{cst} km" if cam else "-"
        print(f"  {origem:<12} | {h0:>8} | {cst_txt:>8} | {trechos:>7} | {it:>6} | {rota_txt}")

    print("\n" + "=" * 72)
    print("                          FIM DOS DESAFIOS ")
    print("=" * 72)