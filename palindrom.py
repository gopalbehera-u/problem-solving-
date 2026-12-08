

def checkpalindrom(name,left,right):
    
    if left>right:
        return "Palindrom"
    # checkpalindrom(name,left+1,right-1)
    if name[left]!=name[right]:
        return "not a palindrom"
    return checkpalindrom(name,left+1,right-1)
    




result=checkpalindrom("madam",0,len("madam")-1)
print(result)