"""
LC 2088 - Count Fertile Pyramids in a Land (H)
https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
Pattern: 2D Dynamic Programming (cùng họ LC 221 Maximal Square)

H[r][c] = chiều cao lớn nhất của kim tự tháp đỉnh ở (r, c)
        = 1 + min(H[r+1][c-1], H[r+1][c], H[r+1][c+1])   nếu grid[r][c] == 1
          (thùng gỗ: ô yếu nhất bên dưới quyết định; "1 +" là hàng của chính đỉnh)
Mỗi ô đóng góp H - 1 kim tự tháp (h = 1 chỉ 1 ô, không tính).
Tính từ hàng m-2 đi NGƯỢC lên 0 (cần H hàng dưới trước); hàng cuối + 2 cột mép giữ nguyên.
Kim tự tháp ngược = đếm xuôi trên grid lật dọc: grid[::-1].

Brute force: mỗi đỉnh, thử mọi h, check cả tam giác | Time ~O(m * n * min(m, n)^2) | Space O(1)
DP:          mỗi ô tính 1 lần từ 3 ô bên dưới         | Time O(m * n)                | Space O(m * n)
Constraints: m * n <= 1e5 -> cần O(m * n)
Edge cases:  1 hàng hoặc < 3 cột -> 0; ô 0 chặn mọi kim tự tháp chứa nó
Bẫy Python:  H = g sẽ sửa luôn grid gốc -> phải copy từng hàng [row[:] for row in g];
             if g[r][c] == 1 (so sánh), không phải = (gán)
"""
from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            H = [row[:] for row in g]
            total = 0
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if g[r][c] == 1:
                        H[r][c] = min(H[r + 1][c - 1], H[r + 1][c], H[r + 1][c + 1]) + 1
                        total += H[r][c] - 1
            return total

        return count(grid) + count(grid[::-1])


if __name__ == "__main__":
    s = Solution()
    assert s.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2
    assert s.countPyramids([[1, 1, 1], [1, 1, 1]]) == 2
    assert s.countPyramids([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]) == 13
    assert s.countPyramids([[1, 1, 1, 1, 1]] * 3) == 14   # 7 xuôi + 7 ngược
    assert s.countPyramids([[1]]) == 0
    print("All tests passed")
