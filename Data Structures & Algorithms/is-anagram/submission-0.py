class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        one = list(s)
        two = list(t)
        one.sort()
        two.sort()
        if len(one)!=len(two):
            return False
        else:
            for i in range(len(one)):
                if one[i]!=two[i]:
                    return False
        return True                
        