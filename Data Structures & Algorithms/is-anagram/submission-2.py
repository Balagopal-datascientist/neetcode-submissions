class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if s == t :
            return True
        elif len(s)!= len(t):
            return False
        else:
            cmd_1,cmd_2={},{}
            for i in range(len(s)):
                cmd_1[s[i]]=1+cmd_1.get(s[i],0)
                cmd_2[t[i]]=1+cmd_2.get(t[i],0)
            return cmd_1==cmd_2

             
