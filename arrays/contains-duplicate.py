class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hashSet = set()


        for n in range(len(nums)):   # in the range of the length of the numbers
            if nums[n] in hashSet: # if the item in the list is in the hashset
                return True
            else:
                hashSet.add(nums[n]) # if the item in the list is not in the hashset, add it to the hashset
        return False
