class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        test_dict={}
        for i in nums:
            test_dict[i]=test_dict.get(i,0) + 1
        test_arr=[]
        for i in range(k):
            key=max(test_dict, key=test_dict.get)
            test_arr.append(key)
            del test_dict[key]
        return test_arr
        