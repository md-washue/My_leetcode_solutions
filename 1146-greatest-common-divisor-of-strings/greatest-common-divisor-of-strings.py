class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:

        if (str1+str2) != (str2+str1):
            return ""
        
        smaller_length= min(len(str1), len(str2))

        for i in range(smaller_length, 0 , -1):
            if len(str1) % i == 0 and len(str2) % i == 0:
                result = str1[:i]
            
                if str1 == result * (len(str1) // i) and str2 == result * (len(str2) // i):
                    return result


        
         
    

str1 = "ABCABC"
str2 = "ABC"
print(Solution().gcdOfStrings(str1,str2))