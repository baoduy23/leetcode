"""
LC 217 - Contains Duplicate (E)
https://leetcode.com/problems/contains-duplicate/
Pattern: Arrays & Hashing (set, dedup)

Brute force: thử mọi cặp (i, j)                  | Time O(n^2)      | Space O(1)
Sort:        nums.sort() rồi so phần tử kề nhau   | Time O(n log n)  | Space O(1) extra* (sửa input)
Optimal:     set + dừng sớm khi gặp trùng         | Time O(n)        | Space O(n)
Edge cases:  mảng rỗng / 1 phần tử -> False, số âm
* Timsort của Python vẫn có thể dùng tới O(n) bộ nhớ tạm.
"""
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

    def containsDuplicateSort(self, nums: List[int]) -> bool:
        """Không dùng thêm bộ nhớ: đổi lại O(n log n) và làm thay đổi input."""
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False


if __name__ == "__main__":
    s = Solution()
    for f in (s.containsDuplicate, s.containsDuplicateSort):
        assert f([1, 2, 3, 1]) is True
        assert f([1, 2, 3, 4]) is False
        assert f([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
        assert f([]) is False
        assert f([7]) is False
        assert f([-1, 0, -1]) is True
    print("All tests passed")
