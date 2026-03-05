ram = [2,4]
price = [10000,20000]

m = (price[1]-price[0])/(ram[1]-ram[0])
c = price[0] - m*ram[0]

print("Mobile price:", m*3 + c)
