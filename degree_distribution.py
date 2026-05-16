import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

file_path = "soc-Epinions1.txt"

G = nx.read_edgelist(file_path, create_using=nx.DiGraph(), nodetype=int)

# out-degree
out_values = [d for n, d in G.out_degree()]

# dağılım
dist = Counter(out_values)

# sıralama
x = sorted(dist.keys())
y = [dist[k] for k in x]

# terminale yazdır (kontrol için)
print("En küçük derece:", min(x))
print("En büyük derece:", max(x))

print("\nİlk 10 derece dağılımı:")
for i in range(min(10, len(x))):
    print(f"Degree {x[i]} -> {y[i]} node")

# grafik
plt.figure(figsize=(8,5))
plt.plot(x, y, marker="o", linestyle="None")
plt.title("Degree Distribution")
plt.xlabel("Degree")
plt.ylabel("Number of nodes")
plt.show()