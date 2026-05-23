class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        setA = []
        setB = []
        for range in s:
            setA.append(range)
            
        for range in t:
            setB.append(range)
        
        setA.sort()
        setB.sort()
        
        if setA == setB:
            return True
        
        else:
            return False
            
        
        
