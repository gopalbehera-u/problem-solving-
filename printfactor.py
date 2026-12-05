def findfactor(num):
    result=[]
    for i in range(1,num+1):
        if num%i==0:
            result.append(i)
    return result



def optimal(num):
    result=[]
    for i in range(1,num//2):
        if num%i:
            result.append(i)
    result.append(num)

    return result

from math import sqrt
def optimal2(num):
    result=[]
    for i in range(1,int(sqrt(num))+1):
        if num%i==0:
            result.append(i)
            if num//i !=i:
                result.append(i)
    return result
