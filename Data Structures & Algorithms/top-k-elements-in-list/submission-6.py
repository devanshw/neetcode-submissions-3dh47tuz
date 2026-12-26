class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        find the k most frequent elements 
        make a counter list
        put the values in heap depending on the freq -second pair val
        '''
        import heapq
        hm = defaultdict(int)
        for n in nums:
            hm[n] += 1
        arr = list(hm.items())

        heap = []
        for num,count in arr:
            heapq.heappush(heap, (count,num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        while heap:
            count,num = heapq.heappop(heap)
            res.append(num)
        return res[::-1]

        



