"""
LC 242 - Valid Anagram (E)
https://leetcode.com/problems/valid-anagram/
Pattern: Arrays & Hashing (đếm tần suất)

Brute force: sort cả 2 chuỗi rồi so              | Time O(n log n) | Space O(n)
Optimal:     mảng 26 ô, +1 cho s, -1 cho t        | Time O(n)       | Space O(1)
Hash map:    dict đếm, +1 cho s, -1 cho t         | Time O(n)       | Space O(k), k = số ký tự khác nhau
Edge cases:  độ dài khác nhau, chuỗi rỗng, ký tự lặp
Follow-up:   Unicode -> mảng 26 ô sai, dùng dict / Counter (Space O(k))
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        return all(x == 0 for x in count)

    def isAnagramHashMap(self, s: str, t: str) -> bool:
        """Chạy đúng cả với Unicode / chữ hoa (không phụ thuộc bộ ký tự)."""
        if len(s) != len(t):
            return False
        count = {}
        for ch_s, ch_t in zip(s, t):
            count[ch_s] = count.get(ch_s, 0) + 1
            count[ch_t] = count.get(ch_t, 0) - 1
        return all(val == 0 for val in count.values())


if __name__ == "__main__":
    s = Solution()
    for f in (s.isAnagram, s.isAnagramHashMap):
        assert f("anagram", "nagaram") is True
        assert f("rat", "car") is False
        assert f("ab", "abc") is False
        assert f("", "") is True
        assert f("aacc", "ccac") is False
    assert s.isAnagramHashMap("đà", "àđ") is True
    assert s.isAnagramHashMap("Ab", "ab") is False
    print("All tests passed")
