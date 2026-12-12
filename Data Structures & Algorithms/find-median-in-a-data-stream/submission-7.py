class MedianFinder:

    def __init__(self):
        # two heaps for left and right half of the list
        # lower -> maxHeap, higher -> minHeap
        self.lower, self.higher = [], []

    def addNum(self, num: int) -> None:
        if self.lower and num > self.lower[0] * -1:
            heapq.heappush(self.higher, num)
        else:
             heapq.heappush(self.lower, num * -1)

        if len(self.lower) > len(self.higher) + 1:
            val = heapq.heappop(self.lower) * -1
            heapq.heappush(self.higher, val)
        if len(self.higher) > len(self.lower) + 1:
            val = heapq.heappop(self.higher) * -1
            heapq.heappush(self.lower, val)

    def findMedian(self) -> float:
        if len(self.lower) > len(self.higher):
            return self.lower[0] * -1
        elif len(self.lower) < len(self.higher):
            return self.higher[0]
        else:
            return (self.lower[0] * -1 + self.higher[0]) / 2.0
        
        