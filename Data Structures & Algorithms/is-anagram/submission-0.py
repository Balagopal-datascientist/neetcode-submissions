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
                if s[i] in compare_dict1.keys():
                    compare_dict1[s[i]]+=1
                else:
                    compare_dict1[s[i]]=1
                if t[i] in compare_dict2.keys():
                    compare_dict2[t[i]]+=1
                else:
                    compare_dict2[t[i]]=1
            if compare_dict1==compare_dict2:
                return True
            else:
                return False 
                
