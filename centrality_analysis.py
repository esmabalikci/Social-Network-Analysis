import networkx as nx

file_path = "soc-Epinions1.txt"
G = nx.read_edgelist(file_path, create_using=nx.DiGraph(), nodetype=int)

print("Node sayısı:", G.number_of_nodes())
print("Edge sayısı:", G.number_of_edges())

# 🔹 1. Degree Centrality
degree_centrality = nx.degree_centrality(G)
top_degree = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 Degree Centrality:")
for node, val in top_degree:
    print(node, val)

# 🔹 2. Betweenness Centrality (OPTIMIZED)
# Büyük graph için sample kullanıyoruz
betweenness = nx.betweenness_centrality(G, k=100, seed=42)
top_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 Betweenness Centrality:")
for node, val in top_betweenness:
    print(node, val)

# 🔹 3. Closeness Centrality
closeness = nx.closeness_centrality(G)
top_closeness = sorted(closeness.items(), key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 Closeness Centrality:")
for node, val in top_closeness:
    print(node, val)

# 🔹 4. PageRank
pagerank = nx.pagerank(G)
top_pagerank = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 PageRank:")
for node, val in top_pagerank:
    print(node, val)