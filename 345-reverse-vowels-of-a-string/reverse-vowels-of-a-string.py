class Solution:
    def reverseVowels(self, s: str) -> str:
        s=list(s)
        left=0
        right=len(s)-1
        vawels="aeiouAEIOU"

        while(left<right):
            if s[left] not in vawels:
                left +=1
                continue
            if s[right] not in vawels:
                right -=1
                continue
            
            s[left],s[right]=s[right],s[left] 
            left +=1
            right -=1
    
        return "".join(s)


        
    

s = "IceCreAm"
print(Solution().reverseVowels(s))