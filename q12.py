data = [(1,0),(2,0),(3,1),(4,1)]
test = 2.5

dist = [(abs(test-x),y) for x,y in data]
dist.sort()

k = 3
label = sum([y for _,y in dist[:k]])

print("Class:", 1 if label>1 else 0)
