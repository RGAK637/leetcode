class Solution:
    def twoSum(self, nums, target):
        prevMap = {}

        for i, n in enumerate(nums):
            diff = target - n

            if diff in prevMap:
                return [prevMap[diff], i]

            prevMap[n] = i


# Create an object of Solution
sol = Solution()

# Test input
nums = [2, 7, 11, 15]
target = 9

# Call the function
answer = sol.twoSum(nums, target)

print(answer)