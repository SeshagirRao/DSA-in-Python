"""def canPlaceFlowers(flowerbed:list,n:int):
    l=len(flowerbed)
    count=0
    if l<=2:
        if 1 not in flowerbed:
            flowerbed[0]=1
            count+=1
    elif l>=3:
        if flowerbed[0]==0 and flowerbed[1]==0:
            flowerbed[0]=1
            count+=1
        for i in range(2, l-1):
            if flowerbed[i-1]==0 and flowerbed[i]==0 and flowerbed[i+1]==0:
                flowerbed[i]=1
                count+=1
        if flowerbed[-1]==0 and flowerbed[-2]==0:
            flowerbed[-1]=1
            count+=1
    return count>=n """


def canPlaceFlowers(flowerbed:list,n:int):
    size=len(flowerbed)
    count=0
    for i in range(size):
        if (i==0 or flowerbed[i-1]==0) and (i==size-1 or flowerbed[i+1]==0) and flowerbed[i]==0:
                flowerbed[i]=1
                count = count+1
    return count>=n



print(canPlaceFlowers([1,0,0,0,1], 1))    # True
print(canPlaceFlowers([1,0,0,0,1], 2))    # False
print(canPlaceFlowers([0,0,1,0,0,0], 2))  # True
print(canPlaceFlowers([0], 1))            # True
print(canPlaceFlowers([1], 1))            # False  (Gap 1)
print(canPlaceFlowers([0,0], 1))          # True   (Gap 2)
print(canPlaceFlowers([0,1], 1))          # False  (Gap 3)
print(canPlaceFlowers([0,1,0,0,0,0,0,1,0,0,1],2))
print(canPlaceFlowers([0,0,0], 1))        # True
print(canPlaceFlowers([1,0,0,0,0], 1))    # True
print(canPlaceFlowers([0,0,0,0,0], 1))    # True
print(canPlaceFlowers([1,0,0,0,1], 0))    # True

