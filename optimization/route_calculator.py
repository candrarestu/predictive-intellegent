import networkx as nx

def build_graph_topology(num_assets):
    """Membangun topologi jaringan untuk algoritma Dijkstra."""
    G = nx.Graph()
    # Membuat rute dummy antar aset (Node u, Node v, Jarak)
    edges = [
        (0, 1, 5), (1, 2, 10), (2, 3, 5), (3, 4, 15),
        (4, 5, 10), (5, 6, 5), (6, 7, 20), (1, 7, 30),
        (0, 8, 10), (8, 9, 15), (9, 10, 5), (10, 11, 10),
        (11, 12, 15), (12, 13, 10), (0, 13, 25), (7, 12, 15)
    ]
    for u, v, dist in edges:
        G.add_edge(u, v, distance=dist)
    return G

def calculate_dijkstra_route(valid_scores, start, target):
    print(f"\n[OPTIMIZATION] Menghitung rute tercepat dan teraman dari Node {start} ke {target}...")
    
    num_assets = len(valid_scores)
    G = build_graph_topology(num_assets)
    
    # Mengubah bobot jalur (Jarak / Skor Anomali)
    for u, v, data in G.edges(data=True):
        score_u = max(valid_scores.get(u, 0.1), 0.01)
        score_v = max(valid_scores.get(v, 0.1), 0.01)
        
        avg_anomaly = (score_u + score_v) / 2
        
        # Jarak dibagi skor anomali (semakin tinggi anomali, bobot semakin kecil/prioritas)
        dynamic_weight = data['distance'] / avg_anomaly
        G[u][v]['weight'] = dynamic_weight
        
    try:
        route = nx.shortest_path(G, source=start, target=target, weight='weight')
        return route
    except nx.NetworkXNoPath:
        return "Tidak ada rute yang tersedia."