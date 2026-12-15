"""Choose a collection for a watchlist, stock prices, sectors and coordinates."""

# watchlist would be a list because you can have interchangeable values
# stock prices would be a dictionary because you are assigning values
# unique sectors would be a set because it removes duplicates
# coordinates would be a tuple because you expect the coordinates to be fixed values

watchlist = ["Apple", "Nvidia", "Tesla"]
stock_prices = {"Apple": 150, "Nvidia": 175, "Tesla": 250}
unique_sectors = {"Technology", "Energy", "Finance"}
coordinates = (10, 20)

print(type(watchlist))
print(type(stock_prices))
print(type(unique_sectors))
print(type(coordinates))
