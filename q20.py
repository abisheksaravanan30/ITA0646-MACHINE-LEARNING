month = [1,4]
sales = [100,250]

m = (sales[1]-sales[0])/(month[1]-month[0])
c = sales[0] - m*month[0]

print("Future sales:", m*6 + c)
