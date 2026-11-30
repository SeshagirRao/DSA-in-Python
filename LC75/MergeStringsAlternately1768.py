def MergeStringsAlternately(s1, s2):
    i,j=0,0
    s3=[]
    #this part is until we do the common length
    while (i<len(s1) and j<len(s2)):
        s3.append(s1[i])
        s3.append(s2[j])
        i=i+1
        j=j+1
    #this 2nd part is dealing the extralength if in any arr
    while i<len(s1):
        s3.append(s1[i])
        i=i+1
    while j<len(s2):
        s3.append(s2[j])
        j=j+1
    return "".join(s3)  #here we are returning the string by converting the resulting arr
"""
This 2nd part can also be delt with the slicing with out anykinda extra loops or conditonals
    s3.extend(s1[i:])
    s3.extend(s2[j:])  #use extend, not append here..! for now it works, but needed to know the difference

    then return..
"""

print(MergeStringsAlternately("chandaluri", "seshagiri"))