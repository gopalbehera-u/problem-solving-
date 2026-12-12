


def is_palindrom(num):
    n=num
    rev=0
    while n!=0:
        lst=n%10
        rev=rev*10+lst
        n=n//10

    return num==rev



print(is_palindrom(0))