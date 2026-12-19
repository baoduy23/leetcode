"""
LC 1844 - Replace All Digits with Characters (E)
https://leetcode.com/problems/replace-all-digits-with-characters/
Pattern: Arrays & Hashing / String simulation

Optimal:     list(s), duyệt index lẻ, shift = chr(ord(c) + x), "".join  | Time O(n) | Space O(n)
Viên gạch:   ord('a') = 97, chr(98) = 'b', int('3') = 3,
             range(1, len(s), 2) -> 1, 3, 5, ...
Bẫy:         string immutable -> s[i] = ... báo TypeError, phải đổi sang list.
             ord(c) + '1' -> TypeError, phải int(s[i]) trước.
Edge cases:  độ dài lẻ ("a1b2c") vẫn an toàn vì range dừng trước len(s);
             s chỉ 1 ký tự -> không có index lẻ, trả nguyên s.
Follow-up:   input không đảm bảo format -> check s[i].isdigit() thay vì index lẻ.
"""


class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = list(s)
        for i in range(1, len(s), 2):
            x = int(s[i])
            arr[i] = chr(ord(s[i - 1]) + x)
        return "".join(arr)


if __name__ == "__main__":
    s = Solution()
    assert s.replaceDigits("a1c1e1") == "abcdef"
    assert s.replaceDigits("a1b2c3d4e") == "abbdcfdhe"
    assert s.replaceDigits("a") == "a"
    assert s.replaceDigits("x0") == "xx"
    print("All tests passed")
