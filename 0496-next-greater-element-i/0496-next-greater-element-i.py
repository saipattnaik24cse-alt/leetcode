class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}          # value -> its next greater element
        stack = []                 # decreasing stack of values

        for x in nums2:
            while stack and stack[-1] < x:
                next_greater[stack.pop()] = x    # x is the answer for the popped value
            stack.append(x)

        # leftover elements in the stack have no greater element to their right
        return [next_greater.get(x, -1) for x in nums1]