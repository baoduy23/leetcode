"""
LC 347 - Top K Frequent Elements (M)
https://leetcode.com/problems/top-k-frequent-elements/
Pattern: Arrays & Hashing (Counter + Heap / Bucket Sort)

Sort:         đếm rồi sort theo freq               | Time O(n log n) | Space O(n)
Min-heap:     giữ heap size k (freq, num)          | Time O(n log k) | Space O(n + k)
Bucket sort:  index = freq, buckets có n + 1 ô     | Time O(n)       | Space O(n)
Ghi chú:     - n + 1 ô vì freq lớn nhất = n (cả mảng 1 giá trị); bucket[0] luôn rỗng.
             - Mỗi ô là list vì nhiều số có thể cùng freq.
             - [[]] * (n + 1) sai: mọi ô trỏ chung 1 list.
Edge cases:  1 phần tử, k = số giá trị khác nhau, nhiều số cùng freq, số âm
"""
import heapq
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """Bucket sort - O(n)."""
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        res = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res
        return res

    def topKFrequentHeap(self, nums: List[int], k: int) -> List[int]:
        """Min-heap kích thước k - O(n log k)."""
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for _, num in heap]


if __name__ == "__main__":
    s = Solution()
    for f in (s.topKFrequent, s.topKFrequentHeap):
        assert sorted(f([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
        assert f([1], 1) == [1]
        assert sorted(f([4, 4, -1, -1, -1, 2], 2)) == [-1, 4]
        assert sorted(f([5, 6, 7], 3)) == [5, 6, 7]
        assert sorted(f([7, 7, 7], 1)) == [7]
    print("All tests passed")
