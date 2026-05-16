import networkx as nx
import matplotlib.pyplot as plt

# veri setini yükle
file_path = "soc-Epinions1.txt"
G = nx.read_edgelist(file_path, create_using=nx.Graph(), nodetype=int)

# community detection
communities = list(nx.community.label_propagation_communities(G))

# node -> community map
node_color_map = {}

for i, community in enumerate(communities):
    for node in community:
        node_color_map[node] = i

# renk listesi
colors = [node_color_map[node] for node in G.nodes()]

# büyük ağ olduğu için örnekleme (hız için)
sample_nodes = list(G.nodes())[:3000]
H = G.subgraph(sample_nodes)

colors_sample = [node_color_map[n] for n in H.nodes()]

# layout (spring layout sosyal ağ için uygun)
plt.figure(figsize=(10, 7))
pos = nx.spring_layout(H, k=0.1)

nx.draw_networkx_nodes(H, pos,
                       node_color=colors_sample,
                       node_size=10,
                       cmap=plt.cm.tab20)

nx.draw_networkx_edges(H, pos, alpha=0.2)

plt.title("Community Visualization (Epinions Sample)")
plt.axis("off")
plt.show()