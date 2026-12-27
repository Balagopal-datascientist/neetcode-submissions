class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if s==t:
            return True
        elif len(s)!= len(t):
            return False 
        else:
            compare_dict1={}
            compare_dict2={}
            for i in range(len(s)):
                compare_dict1[s[i]]= 1 + compare_dict1.get(s[i],0)
                compare_dict2[t[i]]= 1 + compare_dict2.get(t[i],0)

            return compare_dict1==compare_dict2
             
