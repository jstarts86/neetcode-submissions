class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers) - 1):
            for j in range(i+1,len(numbers)):
                num_sum = numbers[i] + numbers[j]
                if num_sum == target:
                    return [i+1, j+ 1]

            