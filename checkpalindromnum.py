
def numpalindrom(num):
    rev=0
    n=num
    while n>0:
        last=n%10
        rev=(rev*10)+last
        n=n//10
    return num==rev
        



print(numpalindrom(1221))
