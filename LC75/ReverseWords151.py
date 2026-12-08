def reverseWords(s:str):
    i=len(s)-1
    j=len(s)-1
    words=[]
    while i>=0:
        if s[i] != " ":
            i-=1
        elif s[i] == " " :
            word=s[i+1 : j+1]
            i-=1
            j=i
            if word:
                words.append(word)
    word = s[: j+1]
    if word:
        words.append(word)
    return " ".join(words)

print("[" + reverseWords("the sky") + "]")
print(reverseWords("the sky is blue"))     # "blue is sky the"
print(reverseWords("  hello world  "))     # "world hello"
print(reverseWords("a good   example"))    # "example good a"
print(reverseWords("single"))  
print("[" + reverseWords("the sky") + "]")          # [sky the]
print("[" + reverseWords("a  b") + "]")             # [b a]
print("[" + reverseWords("  hello world  ") + "]")  # [world hello]
print("[" + reverseWords("single") + "]")           # [single]
            






"""def reverseWords(s:str):
    words=s.split()
    words=words[::-1]
    return " ".join(words)
print(reverseWords("the sky is blue"))     # "blue is sky the"
print(reverseWords("  hello world  "))     # "world hello"
print(reverseWords("a good   example"))    # "example good a"
print(reverseWords("single"))              # "single" """