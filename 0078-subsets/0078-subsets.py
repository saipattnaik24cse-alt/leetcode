
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []

        def backtrack(index, current):
            if index == len(nums):
                result.append(current.copy())
                return

            # Include the current element
            current.append(nums[index])
            backtrack(index + 1, current)

            # Undo the choice
            current.pop()

            # Exclude the current element
            backtrack(index + 1, current)

        backtrack(0, [])
        return result
