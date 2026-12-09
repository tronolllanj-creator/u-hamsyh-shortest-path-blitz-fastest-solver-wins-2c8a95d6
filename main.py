import os
import heapq

def main():
    input_dir = "/input"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    files = os.listdir(input_dir)
    if not files:
        return
    filename = files[0]
    case_id = filename.split('.')[0]
    
    input_path = os.path.join(input_dir, filename)
    output_path = os.path.join(output_dir, f"{case_id}.out")
    
    with open(input_path, "rb") as f:
        data = f.read()
        
    it = map(int, data.split())
    
    N = next(it)
    M = next(it)
    Q = next(it)
    
    adj = [[] for _ in range(N)]
    for _ in range(M):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))
        
    queries_s = [0] * Q
    queries_t = [0] * Q
    for i in range(Q):
        queries_s[i] = next(it)
        queries_t[i] = next(it)
        
    # Group queries by source
    # To maintain input order, we store queries per source along with their original index
    source_queries = {}
    for i in range(Q):
        s = queries_s[i]
        t = queries_t[i]
        if s not in source_queries:
            source_queries[s] = []
        source_queries[s].append((t, i))
        
    answers = [0] * Q
    INF = 10**20
    
    heappush = heapq.heappush
    heappop = heapq.heappop
    
    for s, t_list in source_queries.items():
        # Identify unique targets for this source and map them back
        target_map = {}
        for t, orig_idx in t_list:
            if t == s:
                answers[orig_idx] = 0
            else:
                if t not in target_map:
                    target_map[t] = []
                target_map[t].append(orig_idx)
                
        if not target_map:
            # Only queries to self
            continue
            
        unresolved_count = len(target_map)
        
        dist = [INF] * N
        dist[s] = 0
        pq = [(0, s)]
        
        while pq:
            d, u = heappop(pq)
            if d > dist[u]:
                continue
                
            if u in target_map:
                for orig_idx in target_map[u]:
                    answers[orig_idx] = d
                del target_map[u]
                unresolved_count -= 1
                if unresolved_count == 0:
                    break
                    
            for v, weight in adj[u]:
                nd = d + weight
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
                    
        # Any remaining targets in target_map are unreachable
        for t, idxs in target_map.items():
            for orig_idx in idxs:
                answers[orig_idx] = -1

    # Also handle any (s, t) pairs where t was unreachable and not hit above, 
    # though our logic sets -1 for all remaining in target_map.
    # Wait, what about targets that were never reached and the PQ became empty?
    # They are correctly handled by `target_map` loop at the end of Dijkstra.
    
    out_data = "\n".join(str(answers[i]) for i in range(Q)) + "\n"
    with open(output_path, "wb") as f:
        f.write(out_data.encode("ascii"))

if __name__ == "__main__":
    main()
