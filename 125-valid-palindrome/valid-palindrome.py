class Solution:
    def isPalindrome(self, s: str) -> bool:
        sen=""
        for ch in s:
            if ch.isalnum():
                sen+=ch.lower()
        l=0
        r=len(sen)-1
        while l<=r:
            if sen[l]==sen[r]:
                l+=1
                r-=1
            else:
                return False
        return True
        
