from mapa import mapa_romenia, heuristica_bucareste


def mostrar_fronteira(fronteira):
    if not fronteira:
        print("   Fronteira : [vazia]")
        return
    partes = []
    for f, g, cidade, caminho in fronteira:
        h = f - g
        partes.append(f"{cidade}(f={f} [g={g}+h={h}])")
    print("   Fronteira :", " | ".join(partes))


def expandir(no, explorados):
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


if __name__ == "__main__":
    inicio = 'Arad'
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    print("=" * 72)
    print(f" SIMULAÇÃO DE EXPANSÃO MANUAL (3 RODADAS) - INÍCIO EM {inicio.upper()} ")
    print("=" * 72)

    for rodada in [1, 2, 3]:
        fronteira.sort(key=lambda no: no[0])
        no = fronteira.pop(0)
        f_no, g_no, cidade, caminho_no = no
        h_no = f_no - g_no
        explorados.add(cidade)

        novos_filhos = expandir(no, explorados)
        fronteira = fronteira + novos_filhos

        print(f"[RODADA {rodada}] Expandindo: {cidade}")
        print(f"   Custos    : f={f_no} (g={g_no} + h={h_no})")
        print(f"   Caminho   : {' -> '.join(caminho_no)}")
        nomes_filhos = [f"{filho[2]}(f={filho[0]})" for filho in novos_filhos]
        print(f"   Gerados   : {', '.join(nomes_filhos) if nomes_filhos else 'Nenhum novo nó'}")
        mostrar_fronteira(fronteira)
        print(f"   Explorados: {', '.join(sorted(explorados))} ({len(explorados)} cidade(s))")
        print("-" * 72)

    if fronteira:
        proximo = min(fronteira, key=lambda n: n[0])
        print(f"Próximo nó prioritário na fila: {proximo[2]} (f={proximo[0]})")
    print("=" * 72)