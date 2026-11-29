class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nextGreatEle = {}
        stack = []
        for i in range(len(nums2) - 1, -1, -1):
            while stack and stack[-1] < nums2[i]:
                stack.pop()
            nextGreatEle[nums2[i]] = stack[-1] if stack else -1
            stack.append(nums2[i])
        for i, j in enumerate(nums1):
            nums1[i] = nextGreatEle[j]
        return nums1