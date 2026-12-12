# def countfactors(num):
#     count=0
#     for i in range(1,num+1):
#         if num%i==0:
#             count+=1
#     return count





def countfactors(num):
    count=0
    for i in range(1,num//2+1):
        if num%i==0:
            count+=1
    count+=1
    return count




print(countfactors(14))