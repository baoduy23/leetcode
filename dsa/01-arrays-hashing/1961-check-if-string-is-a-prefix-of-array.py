"""
LC 1961 - Check If String Is a Prefix of Array (E)
https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
Pattern: Arrays & Hashing / String simulation

Ý tưởng:     nối lần lượt words[0], words[1], ... (giữ đúng thứ tự, lấy nguyên chữ)
             - cur == s -> True
             - len(cur) >= len(s) mà khác s -> False ngay (nối thêm chỉ dài ra, không quay lại được)
             - hết words mà vẫn ngắn hơn s -> False
Optimal:     Time O(L) (L = len(s), bỏ qua chi phí copy của +=) | Space O(L)
Edge cases:  đảo thứ tự words không được tính (["banana","apple","cookie"] vs "applebananacookie" -> False);
             không cắt nửa chữ ("ab" vs ["abc"] -> False)
Bẫy:         len(cur) == len(s) chỉ so độ dài, phải so cur == s;
             cur = [] (list) thì cur += "ab" thành ['a','b'] -> phải cur = "".
"""
from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        cur = ""
        for w in words:
            cur += w
            if cur == s:
                return True
            if len(cur) >= len(s):
                return False
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPrefixString("iloveleetcode", ["i", "love", "leetcode", "apples"]) is True
    assert sol.isPrefixString("iloveleetcode", ["apples", "i", "love", "leetcode"]) is False
    assert sol.isPrefixString("applebananacookie", ["banana", "apple", "cookie"]) is False
    assert sol.isPrefixString("ab", ["abc"]) is False
    assert sol.isPrefixString("abc", ["a", "b"]) is False
    print("All tests passed")
