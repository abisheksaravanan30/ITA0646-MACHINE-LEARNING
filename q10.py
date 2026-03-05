data = [1,2,1.5,5,6,5.5]

c1 = [i for i in data if i < 3]
c2 = [i for i in data if i >= 3]

print("Cluster1 mean:", sum(c1)/len(c1))
print("Cluster2 mean:", sum(c2)/len(c2))
