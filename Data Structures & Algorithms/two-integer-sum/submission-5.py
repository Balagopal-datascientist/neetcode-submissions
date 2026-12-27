class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        test_dict={}
        for i,n in enumerate(nums):
            diff=target -n
            if diff in test_dict:
                return [test_dict[diff],i]
            test_dict[n]=i
        


        