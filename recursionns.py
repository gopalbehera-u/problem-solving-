


def func(x,n):
    if n==0:
        return
    print(x)
    func(x,n-1)


# func(x=90,n=4)


#print n using rcusrsin


def print1ton(num):
    print(num)
    if num==5:
        return
    # print(num)
    print1ton(num+1)



# print1ton(0)


def funcc(i,n):
    if i==0:
        return
    # print(i)
    funcc(i-1,n)
    print(i)

funcc(4,1)