"""
LC 3732 - Maximum Product of Three Elements After One Replacement (M)
https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
Pattern: Greedy / Math (top-2 trong 1 lượt quét)

Nhận xét: luôn dùng phần tử thay R = ±10^5 trong bộ 3 (vì mọi |x| <= 10^5, không thiệt),
          chọn dấu R để tích dương -> tích = |a| * |b| * 10^5
          -> chọn 2 số có trị tuyệt đối lớn nhất. len(nums) >= 3 nên luôn còn 1 số để thay.

Brute force: thử mọi index thay × mọi bộ 3           | Time O(n^4)     | Space O(1)
Sort:        sort |x| rồi lấy 2 số cuối              | Time O(n log n) | Space O(n)
Optimal:     1 lượt quét giữ max1, max2              | Time O(n)       | Space O(1)
Edge cases:  có số 0, toàn số âm, 2 số |x| bằng nhau ([5, 5, 1])
Bẫy Python:  10**5 chứ không phải 10^5 (^ là XOR); a.sort() trả về None
"""
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """1 lượt quét - O(n) time, O(1) space."""
        max1 = max2 = 0
        for x in nums:
            v = abs(x)
            if v > max1:
                max2 = max1   # max1 cũ rớt hạng trước
                max1 = v
            elif v > max2:
                max2 = v
        return max1 * max2 * 10**5

    def maxProductSort(self, nums: List[int]) -> int:
        """Sort - O(n log n) time, O(n) space."""
        a = [abs(x) for x in nums]
        a.sort()
        return a[-1] * a[-2] * 10**5


if __name__ == "__main__":
    s = Solution()
    for f in (s.maxProduct, s.maxProductSort):
        assert f([-5, 7, 0]) == 3500000
        assert f([-4, -2, -1, -3]) == 1200000
        assert f([0, 10, 0]) == 0
        assert f([3, 5, 1]) == 1500000
        assert f([5, 5, 1]) == 2500000
    print("All tests passed")
