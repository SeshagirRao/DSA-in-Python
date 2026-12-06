def reverseVowels(s:str):
    p=0
    q=len(s)-1
    v=['A','E','I','O','U','a','e','i','o','u']
    arr=list(s)
    while p<q:
        if arr[p] not in v:
            p+=1
        elif arr[q] not in v:
            q-=1
        else:
            arr[p],arr[q]=arr[q],arr[p]
            p+=1
            q-=1
    return "".join(arr)
print(reverseVowels("IceCreAm"))   # AceCreIm
print(reverseVowels("leetcode"))   # leotcede
print(reverseVowels("hello"))      # holle
print(reverseVowels("xyz"))        # xyz   (no vowels)
print(reverseVowels("a"))          # a     (single char)
print(reverseVowels(""))           # ""    (empty)