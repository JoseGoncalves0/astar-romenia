from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


def detalhar_trechos(caminho):
    trechos = []
    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]
        for vizinho, distancia in mapa_romenia[origem]:
            if vizinho == destino:
                trechos.append((origem, destino, distancia))
                break
    return trechos


if __name__ == "__main__":
    origem = 'Arad'
    destino = 'Bucharest'

    print("=" * 62)
    print(f" RESULTADO DA BUSCA A* : {origem.upper()} -> {destino.upper()} ")
    print("=" * 62)

    caminho, custo = busca_a_estrela(origem, destino)

    if caminho:
        print(f"Rota encontrada : {' -> '.join(caminho)}")
        print(f"Distância total : {custo} km")
        print(f"Heurística (h0) : {heuristica_bucareste[origem]} km (linha reta)")
        print(f"Total de trechos: {len(caminho) - 1} estradas percorridas")
        print("-" * 62)
        print("DETALHAMENTO POR ETAPA:")
        acumulado = 0
        for indice, (cid_a, cid_b, dist) in enumerate(detalhar_trechos(caminho), start=1):
            acumulado += dist
            print(f"  {indice}. {cid_a:<15} -> {cid_b:<15} | +{dist:>3} km (Total: {acumulado:>3} km)")
    else:
        print(f"Não foi possível encontrar um caminho de {origem} até {destino}.")

    print("=" * 62)