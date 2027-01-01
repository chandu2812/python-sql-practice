def first_unique_char(s):
    freq={}
    for char in s:
        freq[char]=freq.get(char,0)+1
    for index,char in enumerate(s):
        if freq[char]==1:
            return index
    return None
print(first_unique_char("saveetha"))
print(first_unique_char("aabbcc"))  