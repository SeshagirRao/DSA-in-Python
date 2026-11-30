def GreatestCommonDivisorofStrings(str1, str2):
    if len(str1)>len(str2):
        short=str2
    else:
        short = str1
    for k in(len(short),0,-1):
        prefix=short[:k]
        if len(str1)%k==0 and len(str2)%k==0:
            if prefix*(len(str1)//k) == prefix *(len(str2)//k)==str2:
                return prefix

    return ""