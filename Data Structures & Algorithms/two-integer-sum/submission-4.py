class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        target_dict = {}

        for idx, val in enumerate(nums):
            complement = target - val

            if complement in target_dict:
                return [target_dict[complement], idx]
            else:
                target_dict[val] = idx
            