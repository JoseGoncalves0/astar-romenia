from mapa import mapa_romenia, heuristica_bucareste

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]

print("=" * 72)
print(" PASSO 1 & 2: INICIALIZAÇÃO DO NÓ E DA FRONTEIRA ")
print("=" * 72)
print(f"Cidade de partida : {inicio}")
print(f"Heurística (h)    : {h} km")
print(f"Nó inicial criado : {no_inicial}")
print(f"Fronteira inicial : {fronteira} (Total: {len(fronteira)} nó)")

print("\n" + "=" * 72)
print(" PASSO 3: RETIRADA DO PRIMEIRO NÓ DA FRONTEIRA ")
print("=" * 72)
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print(f"Nó retirado       : {no}")
print(f"  -> Custo Total (f) : {f_atual}")
print(f"  -> Custo Real  (g) : {g_atual}")
print(f"  -> Cidade Atual    : {cidade_atual}")
print(f"  -> Caminho Atual   : {' -> '.join(caminho)}")
print(f"Fronteira agora   : {fronteira} ({len(fronteira)} nó restante)")

print("\n" + "=" * 72)
print(f" PASSO 4: EXPANSÃO DOS VIZINHOS DE {cidade_atual.upper()} ")
print("=" * 72)
for passo_viz, (vizinho, custo_estrada) in enumerate(mapa_romenia[cidade_atual], start=1):
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

    print(f"\n[Inserção {passo_viz}] Vizinho '{vizinho}' adicionado (estrada: +{custo_estrada} km, h={novo_h} km):")
    for item in fronteira:
        print(f"   - {item[2]:<12} | f={item[0]:<3} (g={item[1]:<3} + h={item[0] - item[1]:<3}) | Rota: {' -> '.join(item[3])}")

print("\n" + "=" * 72)
print(" PASSO 5: FRONTEIRA ORDENADA POR MENOR CUSTO ESTIMADO (f) ")
print("=" * 72)
fronteira.sort(key=lambda no: no[0])
print(f"{'POS':<4} | {'CIDADE':<15} | {'f':<5} | {'g':<5} | {'h':<5} | {'CAMINHO'}")
print("-" * 72)
for pos, item in enumerate(fronteira, start=1):
    f_item, g_item, cid_item, cam_item = item
    h_item = f_item - g_item
    print(f"{pos:<4} | {cid_item:<15} | {f_item:<5} | {g_item:<5} | {h_item:<5} | {' -> '.join(cam_item)}")

print("\n" + "=" * 72)
print(" PASSO 6: SELEÇÃO DO PRÓXIMO NÓ PARA EXPANSÃO ")
print("=" * 72)
proximo = fronteira.pop(0)
print(f"Próximo nó escolhido : {proximo[2]}")
print(f"Custo estimado (f)   : {proximo[0]} (g={proximo[1]} km + h={proximo[0] - proximo[1]} km)")
print(f"Caminho até aqui     : {' -> '.join(proximo[3])}")
print(f"Nós restantes na fila: {len(fronteira)}")
print("=" * 72)