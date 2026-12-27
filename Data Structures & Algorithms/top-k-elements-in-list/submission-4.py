class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        res=[]
        freq =[[] for i in range(len(nums)+1)]
        for i in nums:
            count[i]=1+count.get(i,0)
        for key,v in count.items():
            freq[v].append(key)
        for i in range(len(freq)-1,-1,-1):
            if freq[i]:
                for j in freq[i]:
                    res.append(j)
            if len(res) == k:
                return res

