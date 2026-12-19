class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:

        occ={}

        for i in arr:

            if i not in occ:
                occ[i] =1
            else:
                occ[i] +=1
        
        if((len(occ.values())) == (len(set(occ.values())))):
            return True
        else:
            return False
        



arr = [1, 2, 2, 1, 1, 3]
print(Solution().uniqueOccurrences(arr))