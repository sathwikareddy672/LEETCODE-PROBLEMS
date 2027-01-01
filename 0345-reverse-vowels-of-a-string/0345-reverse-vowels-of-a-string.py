class Solution:
    def reverseVowels(self, s: str) -> str:
        n=list(s)
        left=0
        right=len(s)-1
        while left<right:
            if n[left] not in "AEIOUaeiou":
                left+=1
            if n[right] not in "AEIOUaeiou":
                right-=1
            if n[left] in "AEIOUaeiou" and n[right] in "AEIOUaeiou":
                n[left],n[right]=n[right],n[left]
                left+=1
                right-=1
        return "".join(n)        