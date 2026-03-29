#!/usr/bin/env python3
"""Queue implementations: FIFO, circular, and monotonic."""
import sys

class Queue:
    def __init__(self): self.data = []; self.head = 0
    def enqueue(self, val): self.data.append(val)
    def dequeue(self):
        if self.head >= len(self.data): raise IndexError("empty")
        val = self.data[self.head]; self.head += 1
        if self.head > len(self.data)//2:
            self.data = self.data[self.head:]; self.head = 0
        return val
    def peek(self): return self.data[self.head]
    def __len__(self): return len(self.data) - self.head

class MonotonicQueue:
    """Maintains max element in sliding window."""
    def __init__(self): self.deque = []; self.queue = []
    def push(self, val):
        self.queue.append(val)
        while self.deque and self.deque[-1] < val: self.deque.pop()
        self.deque.append(val)
    def pop(self):
        val = self.queue.pop(0)
        if self.deque and self.deque[0] == val: self.deque.pop(0)
        return val
    def get_max(self): return self.deque[0]

def main():
    q = Queue()
    for i in range(10): q.enqueue(i)
    while q: print(q.dequeue(), end=" ")
    print()
    mq = MonotonicQueue()
    nums = [1,3,-1,-3,5,3,6,7]; k = 3; result = []
    for i, n in enumerate(nums):
        mq.push(n)
        if i >= k: mq.pop()
        if i >= k-1: result.append(mq.get_max())
    print(f"Sliding window max (k={k}): {result}")

if __name__ == "__main__": main()
