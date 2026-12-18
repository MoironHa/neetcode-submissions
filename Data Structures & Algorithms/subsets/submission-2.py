class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        curr = []
        def recur(i):
            print(f" {curr} and i = {i}")
            print(f"added {curr.copy()}")
            
            if i >= len(nums):
                output.append(curr.copy())
                return
            # print(output)
            curr.append(nums[i])
            recur(i + 1)
            curr.pop()
            recur(i + 1)
        recur(0)
        return output
