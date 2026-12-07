class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_d={}
        for i in range(len(nums)):
            if nums[i] in nums_d and nums[i]==target-nums[i]:
                return [nums_d.get(nums[i]),i]
            nums_d[nums[i]]=i;
            next_val=target-nums[i]
            if next_val in nums_d and nums_d.get(next_val)!=i:
               if i >nums_d.get(next_val):
                return [nums_d.get(next_val),i]
               else:
                return [i,nums_d.get(next_val)]
        
        