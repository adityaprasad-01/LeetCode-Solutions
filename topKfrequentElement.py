import heapq


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hash = {}
        for i in nums:
            if i not in hash:
                hash[i] = 0
            hash[i] += 1

        heap = []
        for num, freq in hash.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)

        return [num for freq, num in heap]
