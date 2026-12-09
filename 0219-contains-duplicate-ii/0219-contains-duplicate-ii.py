class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}

        for i, x in enumerate(nums):

            if x in seen:

                previous_index = seen[x]

                if i - previous_index <= k:
                    return True
            
            seen[x] = i

        return False