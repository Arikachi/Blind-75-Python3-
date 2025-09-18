class Solution(object):
    def threeSum(self, nums):
        n = len(nums)
        nums.sort()
        sums = set()

        for j in range(1, n - 1): 
            i = j - 1
            k = j + 1

            while i >= 0 and k < n:
                total = nums[i] + nums[j] + nums[k]
                if total < 0:
                    k += 1
                elif total > 0:
                    i -= 1
                else:
                    triplet = tuple(sorted((nums[i], nums[j], nums[k])))
                    if triplet not in sums:
                        sums.add(triplet)
                    i -= 1
                    k += 1

        return[list(t) for t in sums]