

def rev(num,left,right):
    if left>right:
        print( num)
        return 
    num[left],num[right]=num[right],num[left]

    rev(num,left+1,right-1)



num=[1,2,3,4,5,6,7,89,0]
left=0
right=len(num)-1

rev(num,left,right)

