class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_obj={};
        for num in nums:
            if num not in nums_obj:
                nums_obj[num]=1
            else:
                nums_obj[num]+=1
            if nums_obj[num]>1:
                return True
        return False
        