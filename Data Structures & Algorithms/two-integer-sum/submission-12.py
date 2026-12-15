class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            curr = target - nums[i]
            if curr not in hashmap:
                hashmap[nums[i]] = i
            else:
                return [hashmap[curr], i]
            
    
            
