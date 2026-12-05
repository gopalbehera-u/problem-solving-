

def checkamstrong(num):
    length=len(str(num))
    amotrong=0
    n=num
    while n>0:
        lst=n%10
        amotrong=amotrong+lst**length
        n=n//10
    return amotrong==num


print(checkamstrong(153))
print(checkamstrong(1634))