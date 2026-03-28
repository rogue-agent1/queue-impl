#!/usr/bin/env python3
"""Queue variants — FIFO, priority, circular, bounded."""
import sys, heapq
class PriorityQueue:
    def __init__(self): self.heap=[]
    def push(self, priority, item): heapq.heappush(self.heap, (priority, item))
    def pop(self): return heapq.heappop(self.heap) if self.heap else None
    def peek(self): return self.heap[0] if self.heap else None
    def __len__(self): return len(self.heap)
class BoundedQueue:
    def __init__(self, cap): self.cap=cap; self.data=[]
    def enqueue(self, val):
        if len(self.data)>=self.cap: return False
        self.data.append(val); return True
    def dequeue(self): return self.data.pop(0) if self.data else None
    def is_full(self): return len(self.data)>=self.cap
    def __len__(self): return len(self.data)
def cli():
    pq=PriorityQueue()
    for task, pri in [("low",3),("high",1),("med",2),("urgent",0)]: pq.push(pri, task)
    print("  Priority Queue:")
    while pq: p,t=pq.pop(); print(f"    [{p}] {t}")
    bq=BoundedQueue(3)
    for i in range(5): print(f"  enqueue({i}): {bq.enqueue(i)}")
    print(f"  dequeue: {bq.dequeue()}, len={len(bq)}")
if __name__=="__main__": cli()
