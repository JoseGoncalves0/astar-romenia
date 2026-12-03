from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    """Devolve os km da estrada origem -> destino, ou None se ela não existe."""
    for vizinho, custo in mapa_romenia.get(origem, []):
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0
    for i in range(len(caminho) - 1):
        custo = custo_da_estrada(caminho[i], caminho[i + 1])
        if custo is None:
            return None
        total = total + custo
    return total


def caminho_valido(caminho):
    """Verifica se todas as conexões consecutivas do caminho existem no mapa."""
    return len(caminho) > 0 and custo_do_caminho(caminho) is not None


def detalhar_trechos(caminho):
    """Retorna uma lista de tuplas (origem, destino, distancia) para cada trecho."""
    trechos = []
    for i in range(len(caminho) - 1):
        origem = caminho[i]
        destino = caminho[i + 1]
        distancia = custo_da_estrada(origem, destino)
        trechos.append((origem, destino, distancia))
    return trechos


def mostrar_g_h_f(caminho):
    """
    Para cada cidade do caminho imprime:
    g = custo já percorrido
    h = estimativa da distância que falta
    f = soma de g + h
    """
    print("-" * 68)
    print(f"  {'PASSO':<6} {'CIDADE':<16} {'TRECHO':>8} {'g(n)':>8} {'h(n)':>8} {'f(n)':>8}")
    print("-" * 68)

    for i in range(len(caminho)):
        cidade = caminho[i]
        trecho = 0 if i == 0 else custo_da_estrada(caminho[i - 1], cidade)
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        trecho_str = "-" if i == 0 else f"+{trecho} km"
        print(f"  {i + 1:<6} {cidade:<16} {trecho_str:>8} {g:>8} {h:>8} {f:>8}")

    print("-" * 68)
    custo_total = custo_do_caminho(caminho)
    qtd_estradas = max(0, len(caminho) - 1)
    print(f"  Resumo: {len(caminho)} cidades | {qtd_estradas} estradas | Custo total = {custo_total} km")


def comparar_caminhos(nome_a, caminho_a, nome_b, caminho_b):
    """Compara dois caminhos e exibe a diferença de distância entre eles."""
    custo_a = custo_do_caminho(caminho_a)
    custo_b = custo_do_caminho(caminho_b)

    if custo_a is None or custo_b is None:
        print("  Não foi possível comparar: um ou mais caminhos são inválidos.")
        return

    diferenca = abs(custo_a - custo_b)

    print(f"  {nome_a:<18}: {custo_a:>4} km ({max(0, len(caminho_a) - 1)} trechos)")
    print(f"  {nome_b:<18}: {custo_b:>4} km ({max(0, len(caminho_b) - 1)} trechos)")
    print("-" * 68)
    if custo_a < custo_b:
        print(f"  Melhor rota: {nome_a} (economia de {diferenca} km)")
    elif custo_b < custo_a:
        print(f"  Melhor rota: {nome_b} (economia de {diferenca} km)")
    else:
        print("  As duas rotas possuem exatamente a mesma distância total.")


if __name__ == "__main__":
    print("=" * 68)
    print(" FASE 2: ESTRADAS, CUSTO DE CAMINHOS E VALORES g(n), h(n), f(n) ")
    print("=" * 68)
    print(f"Mapa carregado com {len(mapa_romenia)} cidades e {len(heuristica_bucareste)} heurísticas.")

    print("\n" + "=" * 68)
    print(" PASSO 1: TESTE DO CUSTO DE UMA ESTRADA DIRETA ")
    print("=" * 68)

    custo_arad_sibiu = custo_da_estrada('Arad', 'Sibiu')
    custo_arad_bucharest = custo_da_estrada('Arad', 'Bucharest')

    print(f"  Arad -> Sibiu     : {custo_arad_sibiu} km (estrada direta encontrada)")
    if custo_arad_bucharest is None:
        print("  Arad -> Bucharest : None (não existe estrada direta)")
    else:
        print(f"  Arad -> Bucharest : {custo_arad_bucharest} km")

    por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
    por_pitesti = ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']

    print("\n" + "=" * 68)
    print(" PASSO 2: TESTE DO CUSTO DE CAMINHOS COMPLETOS ")
    print("=" * 68)

    for titulo, rota in [("Por Fagaras", por_fagaras), ("Por Pitesti", por_pitesti)]:
        custo_rota = custo_do_caminho(rota)
        valido = "Sim" if caminho_valido(rota) else "Não"
        print(f"\n  [{titulo}]")
        print(f"    Rota        : {' -> '.join(rota)}")
        print(f"    Rota válida : {valido}")
        print(f"    Custo total : {custo_rota} km")
        print(f"    Heurística  : h({rota[0]}) = {heuristica_bucareste[rota[0]]} km (linha reta)")
        print("    Trechos     :")
        for indice, (cid_origem, cid_destino, dist) in enumerate(detalhar_trechos(rota), start=1):
            print(f"      {indice}. {cid_origem:<15} -> {cid_destino:<15} : {dist:>3} km")

    print("\n" + "=" * 68)
    print(" PASSO 3: TABELA g(n), h(n) E f(n) AO LONGO DOS CAMINHOS ")
    print("=" * 68)

    print("\n  [Rota 1] Valores ao longo do caminho por Fagaras:")
    mostrar_g_h_f(por_fagaras)

    print("\n  [Rota 2] Valores ao longo do caminho por Pitesti:")
    mostrar_g_h_f(por_pitesti)

    print("\n" + "=" * 68)
    print(" PASSO 4: COMPARATIVO ENTRE OS DOIS CAMINHOS ")
    print("=" * 68)
    comparar_caminhos("Por Fagaras", por_fagaras, "Por Pitesti", por_pitesti)

    print("\n" + "=" * 68)
    print("                      FIM DA EXECUÇÃO ")
    print("=" * 68)
