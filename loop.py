from typing import List

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n  # kalau k > n, cukup ambil sisa bagi

        def reverse(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        # 1. Balik seluruh array
        reverse(0, n - 1)
        # 2. Balik bagian pertama (0 sampai k-1)
        reverse(0, k - 1)
        # 3. Balik bagian sisanya (k sampai n-1)
        reverse(k, n - 1)
