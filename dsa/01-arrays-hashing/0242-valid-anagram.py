"""
LC 242 - Valid Anagram (E)
https://leetcode.com/problems/valid-anagram/
Pattern: Arrays & Hashing (đếm tần suất)

Brute force: sort cả 2 chuỗi rồi so              | Time O(n log n) | Space O(n)
Optimal:     mảng 26 ô, +1 cho s, -1 cho t        | Time O(n)       | Space O(1)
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


if __name__ == "__main__":
    s = Solution()
    assert s.isAnagram("anagram", "nagaram") is True
    assert s.isAnagram("rat", "car") is False
    assert s.isAnagram("ab", "abc") is False
    assert s.isAnagram("", "") is True
    assert s.isAnagram("aacc", "ccac") is False
    print("All tests passed")
