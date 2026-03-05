size = [1000,2000]
price = [100000,300000]

m = (price[1]-price[0])/(size[1]-size[0])
c = price[0] - m*size[0]

print("House price:", m*1800 + c)
