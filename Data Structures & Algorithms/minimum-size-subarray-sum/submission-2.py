class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        currsum = 0
        minlen = float('inf')
        i = 0

        for r in range(len(nums)):
            currsum += nums[r]

            while(currsum >= target):
                minlen = min(minlen, r - i + 1)
                currsum -= nums[i]
                i += 1
        
        if minlen == float('inf'): return 0 
        else: return minlen