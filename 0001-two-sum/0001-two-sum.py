class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)

        freq ={}

        for i in range(n):

            complement = target - nums[i]

            if complement in freq:
                return [freq[complement],i]

            freq[nums[i]] = i

        return [] 