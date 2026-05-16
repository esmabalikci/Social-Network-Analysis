import networkx as nx
import random

file_path = "soc-Epinions1.txt"

G = nx.read_edgelist(file_path, create_using=nx.DiGraph(), nodetype=int)

# Büyük SCC (bağlı bileşen)
largest_cc = max(nx.strongly_connected_components(G), key=len)
subgraph = G.subgraph(largest_cc).copy()

nodes = list(subgraph.nodes())

# 🔥 sampling (hesabı hızlandırır)
sample_size = 200
sample_nodes = random.sample(nodes, sample_size)

total_distance = 0
count = 0

for i in range(len(sample_nodes)):
    for j in range(i + 1, len(sample_nodes)):
        try:
            dist = nx.shortest_path_length(subgraph, sample_nodes[i], sample_nodes[j])
            total_distance += dist
            count += 1
        except:
            continue

avg_geo_distance = total_distance / count

print("Örneklem Jeodezik Uzaklık:", avg_geo_distance)
print("Örnek çift sayısı:", count)