def leneghtofsubstring(s):
    seen=set()
    left=0
    max_length=0
    for right in range(len(s)):
        char=s[right]

        while char in seen:
            seen.remove(s[left])
            left+=1

        seen.add(char)


        window_length=right-left+1

        max_length=max(max_length,window_length)
    return max_length


print(leneghtofsubstring("abcabcbb"))