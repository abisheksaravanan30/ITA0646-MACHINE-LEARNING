import math

x = 2
w = 1
b = -2

z = w*x + b
y = 1/(1+math.exp(-z))

print("Output:", y)
