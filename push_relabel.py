#!/usr/bin/env python3
"""Push-relabel max flow — O(V²E) with FIFO selection."""
from collections import deque

class PushRelabel:
    def __init__(self, n):
        self.n = n; self.cap = [[0]*n for _ in range(n)]
        self.flow = [[0]*n for _ in range(n)]
    def add_edge(self, u, v, c): self.cap[u][v] += c
    def max_flow(self, s, t):
        n = self.n; h = [0]*n; h[s] = n
        excess = [0]*n; active = deque()
        for v in range(n):
            if self.cap[s][v] > 0:
                self.flow[s][v] = self.cap[s][v]; self.flow[v][s] = -self.cap[s][v]
                excess[v] = self.cap[s][v]; excess[s] -= self.cap[s][v]
                if v != t: active.append(v)
        while active:
            u = active[0]
            pushed = False
            for v in range(n):
                if self.cap[u][v] - self.flow[u][v] > 0 and h[u] == h[v]+1:
                    d = min(excess[u], self.cap[u][v] - self.flow[u][v])
                    self.flow[u][v] += d; self.flow[v][u] -= d
                    excess[u] -= d; excess[v] += d
                    if v != s and v != t and excess[v] == d: active.append(v)
                    if excess[u] == 0: pushed = True; break
                    pushed = True
            if excess[u] == 0: active.popleft()
            elif not pushed:
                min_h = float('inf')
                for v in range(n):
                    if self.cap[u][v] - self.flow[u][v] > 0: min_h = min(min_h, h[v])
                h[u] = min_h + 1
        return excess[t]

def main():
    pr = PushRelabel(6)
    for u,v,c in [(0,1,16),(0,2,13),(1,2,10),(1,3,12),(2,1,4),(2,4,14),(3,2,9),(3,5,20),(4,3,7),(4,5,4)]:
        pr.add_edge(u,v,c)
    print(f"Max flow: {pr.max_flow(0,5)}")

if __name__ == "__main__": main()
