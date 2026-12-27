class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False

        target = sum(nums) // 2
        dp = set()
        dp.add(0)

        for i in range(len(nums)):
            newDP = dp.copy()

            for j in dp:
                newDP.add(j + nums[i])
            dp = newDP
        
        return True if target in dp else False