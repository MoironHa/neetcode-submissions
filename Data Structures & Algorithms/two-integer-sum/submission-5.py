class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            if nums[i] in hashmap:
                return [hashmap[nums[i]], i]
            curr = target - nums[i]
            
            if curr not in hashmap:
                hashmap[curr] = i
            
    
            
