"""
LC 1 - Two Sum (E)
https://leetcode.com/problems/two-sum/
Pattern: Arrays & Hashing (hash map complement)

Brute force: thử mọi cặp (i, j), i < j            | Time O(n^2) | Space O(1)
Optimal:     1 lượt + dict {giá trị: index},
             tra complement TRƯỚC rồi mới thêm num  | Time O(n)   | Space O(n)
Edge cases:  [3, 3] (duplicate), [3, 2, 4] (không dùng 1 phần tử 2 lần),
             số âm / số 0, không có đáp án -> return []
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    assert s.twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert s.twoSum([1, 2], 10) == []
    print("All tests passed")
