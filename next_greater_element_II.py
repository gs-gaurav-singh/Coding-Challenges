class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        
        output = [-1] * len(nums)
        stack = []
        n = len(nums)

        for i in range(2 * n):
            current_index = i % n
            current_num = nums[current_index]

            while stack and current_num > nums[stack[-1]]:
                stack_index = stack.pop()
                output[stack_index] = current_num
            stack.append(current_index)

        return output
