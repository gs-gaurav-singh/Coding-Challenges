class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        next_greater = {}
        stack = []

        for x in nums2:
            while stack and stack[-1] < x:
                popped = stack.pop()
                next_greater[popped] = x
            stack.append(x)

        if stack:
            for num in stack:
                next_greater[num] = -1

        return [next_greater.get(n, 1) for n in nums1]
