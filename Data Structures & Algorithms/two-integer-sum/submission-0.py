class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        current_ele = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in current_ele:
                if i > current_ele[diff]:
                    return [current_ele[diff], i]
                return [i, current_ele[diff]]
            else:
                current_ele[nums[i]] = i