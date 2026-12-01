def maximuimprofit(prices):
    minprice=float('inf')
    maxprofit=0
    for price in prices:
        minprice=min(minprice,price)
        profit=price-minprice
        maxprofit=max(profit,maxprofit)

    return maxprofit



prices = [7, 1, 5, 3, 6, 4]
# prices = [9, 7, 4, 2]
print(maximuimprofit(prices))