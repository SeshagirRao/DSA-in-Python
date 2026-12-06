class Solution():
    def KidsWithCandies(self, candies:list, extraCandies:int):
        maxi=max(candies)
        maxCandies=[]
        for i in candies:
            maxCandies.append(i+extraCandies >= maxi)
        return maxCandies
        """
            if i+extraCandies >= maxi:
                maxCandies.append(True)
            else:
                maxCandies.append(False)

        return maxCandies """
sol=Solution()
print(sol.KidsWithCandies([7,4,3,9,6],5))
print(sol.KidsWithCandies([2,3,5,1,3],3))


            
