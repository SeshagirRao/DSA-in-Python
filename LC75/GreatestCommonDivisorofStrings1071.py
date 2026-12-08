"""
def greatestCommonDivisorOfStrings(str1, str2):
    if len(str1)>=len(str2):
        short = str2
    else:
        short = str1
    for i in range(len(short), 0, -1):
        prefix = short[:i]
        if len(str1)%i==0 and len(str2)%i==0:
            if prefix*(len(str1)//i)==str1 and prefix*(len(str2)//i)==str2:
                return prefix

    return ""

string1 = input("Enter 1st string: ")
string2 = input("Enter 2nd string: ")
print(greatestCommonDivisorOfStrings(string1, string2))

"""
from math import gcd 
def greatestCommonDivisorOfStrings(str1, str2):
    if str1+str2 != str2+str1:
        return ""
    else:
        k=gcd(len(str1),len(str2))
        prefix = str2[:k]
        return prefix

#Add the comment we discussed (concat = Gate 2, GCD = Gate 1) so future-you remembers why.
#Since the concat check passed, both strings are made of the same small block, so any length that divides both works. The GCD is the largest one."

print(greatestCommonDivisorOfStrings("ABCABC", "ABC"))   # ABC
print(greatestCommonDivisorOfStrings("ABABAB", "ABAB"))  # AB
print(greatestCommonDivisorOfStrings("LEET", "CODE"))    # (empty)





