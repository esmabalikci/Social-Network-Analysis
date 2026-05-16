import networkx as nx
import random
import math

G = nx.read_edgelist("soc-Epinions1.txt", comments='#', create_using=nx.DiGraph(), nodetype=int)

nodes = list(G.nodes())
sample = random.sample(nodes, 1000)

def aa(u, v):
    Nu = set(G.successors(u))
    Nv = set(G.successors(v))

    score = 0
    for z in Nu & Nv:
        deg = len(list(G.successors(z)))
        if deg > 1:
            score += 1 / math.log(deg)

    return score

results = []

for i in range(len(sample)):
    for j in range(i+1, len(sample)):
        u, v = sample[i], sample[j]
        s = aa(u, v)
        if s > 0:
            results.append((u, v, s))

results.sort(key=lambda x: x[2], reverse=True)

print("ADAMIC ADAR TOP 10")
print(results[:10])