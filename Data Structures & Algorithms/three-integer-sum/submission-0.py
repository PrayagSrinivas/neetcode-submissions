class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for index in range(len(nums)):
            #Duplicate Triplet Check
            if index > 0 and nums[index] == nums[index - 1]: continue

            left = index + 1
            right = len(nums) - 1

            while left < right:
                answer = nums[left] + nums[right] + nums[index]

                if answer > 0:
                    right -= 1
                elif answer < 0:
                    left += 1
                else:
                    result.append([nums[left], nums[right], nums[index]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return result
        