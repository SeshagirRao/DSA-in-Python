def reverseWords(s:str):
    i=len(s)-1
    j=len(s)-1
    words=[]
    while i>=0:
        if s[i] != " ":
            i-=1
        elif s[i] == " " :
            word=s[i+1 : j+1]
            j=i
            i-=1
            words.append(word)
    if i == 0:
        word = s[: j+1]
        words.append(word)
    return " ".join(words)

print(reverseWords("the sky is blue"))     # "blue is sky the"
print(reverseWords("  hello world  "))     # "world hello"
print(reverseWords("a good   example"))    # "example good a"
print(reverseWords("single"))  
            






"""def reverseWords(s:str):
    words=s.split()
    words=words[::-1]
    return " ".join(words)
print(reverseWords("the sky is blue"))     # "blue is sky the"
print(reverseWords("  hello world  "))     # "world hello"
print(reverseWords("a good   example"))    # "example good a"
print(reverseWords("single"))              # "single" """