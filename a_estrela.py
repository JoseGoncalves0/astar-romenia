from mapa import mapa_romenia, heuristica_bucareste


def resumo_fronteira(fronteira):
    if not fronteira:
        return '[vazia]'
    return ' | '.join(f'{cidade}(f={f}, g={g})' for f, g, cidade, caminho in fronteira)


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print("=" * 74)
        print(f" BUSCA A* : {inicio.upper()} -> {objetivo.upper()} ")
        print("=" * 74)

    while fronteira:
        iteracao = iteracao + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(f"[Iteração {iteracao:02d}] Retirado: {cidade_atual:<15} | "
                  f"g={g_atual:<3} + h={heuristica[cidade_atual]:<3} -> f={f_atual}")

        if cidade_atual == objetivo:
            if mostrar:
                print(f"   >>> OBJETIVO ALCANÇADO em {iteracao} iterações ({len(explorados)} cidades expandidas)!")
            return caminho, g_atual

        if cidade_atual in explorados:
            if mostrar:
                print(f"   (Descartado: {cidade_atual} já foi explorada por um caminho melhor)")
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print(f"   Fronteira ({len(fronteira)}): {resumo_fronteira(fronteira)}")
            print("-" * 74)

    return None, float('inf')


def calcular_trechos(caminho, grafo):
    detalhes = []
    for i in range(len(caminho) - 1):
        cid_a, cid_b = caminho[i], caminho[i + 1]
        for viz, dist in grafo.get(cid_a, []):
            if viz == cid_b:
                detalhes.append((cid_a, cid_b, dist))
                break
    return detalhes


def main():
    origem_principal = 'Arad'
    destino_principal = 'Bucharest'
    caminho, custo = busca_a_estrela(origem_principal, destino_principal,
                                     mapa_romenia, heuristica_bucareste)

    print("\n" + "=" * 74)
    print(" RESULTADO DA BUSCA PRINCIPAL ")
    print("=" * 74)

    if caminho:
        print(f"Caminho encontrado : {' -> '.join(caminho)}")
        print(f"Custo real total   : {custo} km em {len(caminho) - 1} passos")
        print(f"Heurística inicial : {heuristica_bucareste[origem_principal]} km (linha reta)")
        print("Etapas da viagem   :")
        for idx, (a, b, d) in enumerate(calcular_trechos(caminho, mapa_romenia), start=1):
            print(f"   {idx}. {a:<15} -> {b:<15} (+{d} km)")
    else:
        print("Não foi possível encontrar um caminho.")

    print("-" * 74)
    if caminho and custo == 418 and len(caminho) - 1 == 4:
        print("VALIDAÇÃO: Conferido com o gabarito do livro (418 km, 4 passos).")
    else:
        print("ATENÇÃO: O livro espera 418 km em 4 passos. Revise o código.")

    print("\n" + "=" * 74)
    print(" SIMULAÇÃO DE OUTRAS ORIGENS ATÉ BUCHAREST (SEM RASTRO) ")
    print("=" * 74)
    print(f"{'ORIGEM':<14} | {'CUSTO':<8} | {'PASSOS':<7} | {'ROTA ÓTIMA'}")
    print("-" * 74)

    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        caminho_alt, custo_alt = busca_a_estrela(
            origem, 'Bucharest', mapa_romenia,
            heuristica_bucareste, mostrar=False
        )

        if caminho_alt:
            passos_alt = len(caminho_alt) - 1
            print(f"{origem:<14} | {custo_alt:>4} km  | {passos_alt:<7} | {' -> '.join(caminho_alt)}")
        else:
            print(f"{origem:<14} | {'---':<8} | {'---':<7} | Não foi possível encontrar um caminho.")

    print("=" * 74)


if __name__ == '__main__':
    main()