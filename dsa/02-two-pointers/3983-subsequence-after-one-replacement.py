"""
LC 3983 - Subsequence After One Replacement (M)
https://leetcode.com/problems/subsequence-after-one-replacement/
Pattern: Two Pointers + Prefix / Suffix (ghép LC 392 Is Subsequence + ý tưởng LC 238)

Thay 1 ký tự = biến s[i] thành wildcard. Chia s thành s[:i] | ? | s[i+1:]:
  pre[i]   = ô đầu tiên của t còn trống sau khi khớp s[:i] SỚM NHẤT (2 con trỏ từ trái)
  suf[i+1] = ô bắt đầu MUỘN NHẤT mà s[i+1:] còn khớp được (2 con trỏ từ phải)
  wildcard ở i hợp lệ <=> pre[i] < suf[i+1] (còn ít nhất 1 ô của t ở giữa)
Sentinel: khớp hỏng thì pre > m, suf < 0 -> phép so sánh tự sai, khỏi cần if.
s đã là subsequence sẵn -> "thay s[i] bằng chính nó" vẫn thỏa điều kiện.

Brute force: thử từng i làm wildcard, check lại 2 con trỏ | Time O(n * m) | Space O(1)
Optimal:     prefix + suffix                            | Time O(n + m) | Space O(n)
             (mỗi con trỏ j chỉ đi 1 chiều nên while lồng trong for vẫn O(n + m))
Bẫy:         n, m = len(s), len(t) — gán ngược sẽ IndexError ở vòng suf
             (short-circuit của `and` che lỗi ở vòng pre).
"""


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            j += 1
            pre[i + 1] = j

        suf = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suf[i] = j
            j -= 1

        if n == 0:
            return True
        return any(pre[i] < suf[i + 1] for i in range(n))


if __name__ == "__main__":
    sol = Solution()
    assert sol.canMakeSubsequence("cat", "chat") is True
    assert sol.canMakeSubsequence("plane", "apple") is False
    assert sol.canMakeSubsequence("ab", "ca") is False
    assert sol.canMakeSubsequence("xb", "ab") is True
    assert sol.canMakeSubsequence("abc", "ab") is False
    print("All tests passed")
