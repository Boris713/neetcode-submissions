class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # map of nums and index
        # check if target - curr num in map

        subtracted_num_dict = {}

        for (i,num) in enumerate(nums):
            curr_check = target - num
            if curr_check in subtracted_num_dict:
                return [subtracted_num_dict[curr_check], i]
            subtracted_num_dict[num] = i
