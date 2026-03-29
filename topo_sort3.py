#!/usr/bin/env python3
"""Topological sort — both Kahn's BFS and DFS approaches."""
import sys
from collections import deque

def kahn(n, adj):
    indeg = [0]*n
    for u in range(n):
        for v in adj[u]: indeg[v] += 1
    q = deque(u for u in range(n) if indeg[u] == 0); order = []
    while q:
        u = q.popleft(); order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return order if len(order) == n else None

def dfs_topo(n, adj):
    visited = [0]*n; order = []; cycle = [False]
    def dfs(u):
        if cycle[0]: return
        visited[u] = 1
        for v in adj[u]:
            if visited[v] == 1: cycle[0] = True; return
            if visited[v] == 0: dfs(v)
        visited[u] = 2; order.append(u)
    for u in range(n):
        if visited[u] == 0: dfs(u)
    return order[::-1] if not cycle[0] else None

def main():
    adj = [[1,2],[3],[3],[4],[]]
    print(f"Kahn: {kahn(5, adj)}")
    print(f"DFS:  {dfs_topo(5, adj)}")
    adj_cycle = [[1],[2],[0]]
    print(f"Cycle (Kahn): {kahn(3, adj_cycle)}")

if __name__ == "__main__": main()
