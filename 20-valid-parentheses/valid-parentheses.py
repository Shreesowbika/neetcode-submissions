class Solution:
    def isValid(self, s: str) -> bool:
        ins={")":"(","]":"[","}":"{"}
        a=[]
        if len(s)%2!=0:
            return False
        for i in s:
            if i in ["(","[","{"]:
                a.append(i)
            elif a and ins[i]==a[-1]:
                a.pop()
            else:
                return False
        return not a