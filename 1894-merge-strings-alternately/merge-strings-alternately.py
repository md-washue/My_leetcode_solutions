class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = ""

        for i in range(max(len(word1) , len(word2))):
            if i <(len(word1)):
                merged += word1[i]
            if i<(len(word2)):
                merged += word2[i]
    
        return merged

            


    


word1 = "abc"
word2 = "pqr"
Solution().mergeAlternately(word1, word2)
