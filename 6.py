import math

X = [1,2,3,4]
y = [0,0,1,1]

mean0 = sum([X[i] for i in range(len(X)) if y[i]==0])/2
mean1 = sum([X[i] for i in range(len(X)) if y[i]==1])/2

test = 2.5

if abs(test-mean0) < abs(test-mean1):
    print("Class: 0")
else:
    print("Class: 1")
