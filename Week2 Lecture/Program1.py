import random
from Functions import findLengthArr, trade

arrays = [
    ['Ali', 'Veli', 'Hasan', 'Cemal', 'Sıla', 'Damla'],
    ['Hasan', 'Cemal', 'Sıla', 'Damla'],
    ['Sıla', 'Damla'],
    ['Ali', 'Veli', 'Hasan', 'Ali', 'Veli', 'Hasan', 'Cemal', 'Sıla', 'Damla'],
    ['Ali', 'Veli', 'Hasan', 'Cemal', 'Sıla', 'Damla'],
]
for i in arrays:
    a = findLengthArr(i)
    print(a)
    trade(a)


def rsi(val):
    if val < 20:
        print("Buy Stock------------------")
    elif val > 80:
        print("-----------------Sell Stock")
    else:
        print("----------Hold On----------")


while True:
    r = random.randint(1, 100)
    rsi(r)
