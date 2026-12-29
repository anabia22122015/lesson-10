#input an integer
n= int(input("enter any number whose sum you want to find"))
sum=0

#iteratemfor n+1 times:i = 1 to n + 1
for i in range(1,n+1):
    sum = sum + i
print("sum =", sum)