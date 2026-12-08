
def fibbonaci(num):
    if num==0 or num==1:
        return num
    return fibbonaci(num-1)+fibbonaci(num-2)



print(fibbonaci(5))