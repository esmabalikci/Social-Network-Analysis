import networkx as nx

file_path = "soc-Epinions1.txt"

G = nx.read_edgelist(file_path, create_using=nx.DiGraph(), nodetype=int)

# Yönlü ağ için clustering (NetworkX bunu otomatik handle eder)
avg_clustering = nx.average_clustering(G.to_undirected())

print("Ortalama Kümelenme Katsayısı:", avg_clustering)