import networkx as nx
import random

G = nx.read_edgelist("soc-Epinions1.txt", comments='#', create_using=nx.DiGraph(), nodetype=int)

nodes = list(G.nodes())

sample = random.sample(nodes, 1000)

def cn(u, v):
    return len(set(G.successors(u)) & set(G.successors(v)))

results = []

for i in range(len(sample)):
    for j in range(i+1, len(sample)):
        u, v = sample[i], sample[j]
        s = cn(u, v)
        if s > 0:
            results.append((u, v, s))

results.sort(key=lambda x: x[2], reverse=True)

print("CN TOP 10")
print(results[:10])