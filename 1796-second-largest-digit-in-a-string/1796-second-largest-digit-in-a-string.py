class Solution:
    def secondHighest(self, s: str) -> int:
        n=[]
        for i in s:
            if i.isdigit():
                n.append(i)
        n=list(set(n))
        n.sort()
        if len(n)<2:
            return -1
        return int(n[-2])
        

        