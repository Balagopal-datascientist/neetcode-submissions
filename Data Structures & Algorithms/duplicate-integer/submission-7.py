class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mylist=set()
        for i in nums:
            if i in mylist:
                return True
            mylist.add(i)
        return False
