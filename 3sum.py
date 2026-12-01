

def threesum(arr,target):
    arr.sort()
    i=0
    result=[]
    for i in range(len(arr)-2):
        left=i+1
        right=len(arr)-1
        while left <right:
            if arr[i]+arr[left]+arr[right]<target:
                left+=1
            elif arr[i]+arr[left]+arr[right]>target:
                right-=1
            elif arr[i]+arr[left]+arr[right]==target:
                result.append([arr[i],arr[left],arr[right]])
                right-=1
                left+=1
    return result


arr = [-1, 0, 1, 2, -1, -4]
target = 0

print(threesum(arr,target))


