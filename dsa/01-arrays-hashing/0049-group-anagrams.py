"""
LC 49 - Group Anagrams (M)
https://leetcode.com/problems/group-anagrams/
Pattern: Arrays & Hashing (chọn key cho hash map)

m = số chuỗi, n = độ dài tối đa mỗi chuỗi
Key đếm 26 ô: tuple(count) làm key | Time O(m * n)       | Space O(m * n)
Key sort:     "".join(sorted(s))   | Time O(m * n log n) | Space O(m * n)
Ghi chú:     list không hashable -> đổi sang tuple / str.
             Key sort chạy được với Unicode/chữ hoa; thực tế trên LeetCode thường
             nhanh hơn vì sorted() chạy bằng C (n <= 100).
Edge cases:  [""] -> [[""]], ["a"] -> [["a"]], tất cả cùng 1 nhóm, không chuỗi nào trùng nhóm
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s)
        return list(res.values())

    def groupAnagramsSort(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))  # "eat" -> "aet"
            res[key].append(s)
        return list(res.values())


def _normalize(groups: List[List[str]]) -> List[List[str]]:
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    for f in (s.groupAnagrams, s.groupAnagramsSort):
        assert _normalize(f(["eat", "tea", "tan", "ate", "nat", "bat"])) == \
            _normalize([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
        assert f([""]) == [[""]]
        assert f(["a"]) == [["a"]]
        assert _normalize(f(["abc", "bca", "cab"])) == [["abc", "bca", "cab"]]
        assert _normalize(f(["ab", "cd"])) == [["ab"], ["cd"]]
    print("All tests passed")
