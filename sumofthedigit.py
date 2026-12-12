

def sumdigit(num):
    if num==0:
        return 0
    last=num%10
    return last+sumdigit(num//10)




print(sumdigit(20224))
