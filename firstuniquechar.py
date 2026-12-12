

def first_uniquechar(text):
    freq={

    }
    for char in text:
        freq[char]=freq.get(char,0)+1

    for key,value in freq.items():
        if value==1:
            return key
    return None


print(first_uniquechar("aabbc"))