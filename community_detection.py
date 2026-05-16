import networkx as nx

# veri setini yükle
file_path = "soc-Epinions1.txt"
G = nx.read_edgelist(file_path, create_using=nx.Graph(), nodetype=int)

# topluluk tespiti (Label Propagation yöntemi)
communities = list(nx.community.label_propagation_communities(G))

# topluluk sayısı
print("Toplam topluluk (grup) sayısı:", len(communities))