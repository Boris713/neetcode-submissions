class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_mapping = {}

        for num in nums:
            if num in duplicate_mapping:
                duplicate_mapping[num] += 1
                return True
            else:
                duplicate_mapping[num] = 1
        return False