import numpy as np
# prices=[99,100,5000,60]
# final_prices=[]
# for price in prices:
#     x=(price*10/100)
#     final_price= price - x
#     final_prices.append(final_price)
#     print(x)
# print(final_prices)
# print(x)
prices=np.array([99,100,5000,60])
discount=10/100
x=(prices*discount)
price= prices- x
print(price)
print(x)
print(np.add(x,price))
 