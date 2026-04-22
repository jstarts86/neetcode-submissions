class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # hashmap if there are any repeats
        my_dict = {}
        for num in nums:
            if my_dict.get(num) is not None:
                return True
            else:
                my_dict[num] = num
                print(my_dict[num])
        return False
        