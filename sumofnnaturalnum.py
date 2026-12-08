

def summ(sum,i,n):
    if i>n:
        print(sum)
        return

    
    summ(sum+i,i+1,n)


# summ(0,1,6)



def functinalsum(num):
    if num==0:
        return 0
    return num+functinalsum(num-1) 


print(functinalsum(10))