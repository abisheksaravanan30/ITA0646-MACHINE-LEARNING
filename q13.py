year = [2000,2015]
price = [5000,25000]

m = (price[1]-price[0])/(year[1]-year[0])
c = price[0] - m*year[0]

print("Car price:", m*2022 + c)
