# TODAY'S LECTURE TOPICS == Dimensional Arrays, Error Exception, Function, Loop AND Condition

# DIMENSIONAL ARRAYS
A = [['a', 'b', 'c', 'd'],
     ['b', 't', 'g'],
     ['s', 't', 'm']
     ]

print(f"Length of Array A = {len(A)}")
for i in A:
    for j in i:
        print(j, end="=> ")

print()
print("--------------------------------------------------")
print()


# Find the Array Length of the Array without the len() function
# For ile yaptık, While ile yaptık.
# ErrorException = Try catch kullanmayı öğrendik.


# Bu bir PROCEDURE fonksiyonu değil, bir return değeri olduğu için FUNCTION oluyor.
# PROCEDURE fonksiyonlarında bir return değeri olmuyor.

def findLengthArr(arr):
    # Kod içinde ki yorum satırları hata kontrolü yapmak için yazıldı, normalde gereksizler.
    cnt = 0
    try:
        while True:
            if arr[cnt] is not None:
                # print(arr[cnt])
                # print(cnt)
                cnt += 1
    except IndexError:
        # print(cnt)
        return cnt


# B = ['yahya', 'hamza', 'musa', 'ali']
# print(f"Length of the A array is = {findLengthArr(B)}")
# print(type(findLengthArr(B)))


# Kullanıcının girdiği veriyi çift mi tek mi diye kontrol eden fonksiyon yaz.

def trade(val):
    if val % 2 == 0:
        print("Even")
    else:
        print("Odd")


# print(f"Enter a number = ")
# a = int(input())
# print(f"{a} this number is", end=" ")
# trade(a)
