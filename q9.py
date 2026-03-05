x = [1,2,3,4]
y = [2,4,6,8]

n = len(x)
m = (n*sum([x[i]*y[i] for i in range(n)]) - sum(x)*sum(y)) / (n*sum([i*i for i in x]) - sum(x)**2)
c = (sum(y) - m*sum(x))/n

pred = m*5 + c
print("Prediction:", pred)
