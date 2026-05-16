import networkx as nx

# veri dosyasını indirip path ver (soc-Epinions1.txt)
# SNAP formatı: kaynak hedef
file_path = "soc-Epinions1.txt"

G = nx.read_edgelist(file_path, create_using=nx.DiGraph(), nodetype=int)

n = G.number_of_nodes()
m = G.number_of_edges()

density = m / (n * (n - 1))

print("Düğüm sayısı (n):", n)
print("Bağlantı sayısı (m):", m)
print("Ağ yoğunluğu:", density)