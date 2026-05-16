import networkx as nx
import random

G = nx.read_edgelist("soc-Epinions1.txt", comments='#', create_using=nx.DiGraph(), nodetype=int)

nodes = list(G.nodes())
sample = random.sample(nodes, 1000)

def jaccard(u, v):
    Nu = set(G.successors(u))
    Nv = set(G.successors(v))

    if len(Nu | Nv) == 0:
        return 0

    return len(Nu & Nv) / len(Nu | Nv)

results = []

for i in range(len(sample)):
    for j in range(i+1, len(sample)):
        u, v = sample[i], sample[j]
        s = jaccard(u, v)
        if s > 0:
            results.append((u, v, s))

results.sort(key=lambda x: x[2], reverse=True)

print("JACCARD TOP 10")
print(results[:10])