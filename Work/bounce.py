# bounce.py
#
# Exercise 1.5
high_start = 100
high_fat = 3/5
num = 1


while num <=10:
    high_start = high_start * high_fat
    print(num,round(high_start,4))
    num = num +1

