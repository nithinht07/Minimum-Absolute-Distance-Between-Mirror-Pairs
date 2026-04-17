from collections import defaultdict

class Solution:
    def solveQueries(self, nums, queries):
        n = len(nums)
        
        # Step 1: group indices by value
        pos = defaultdict(list)
        for i, val in enumerate(nums):
            pos[val].append(i)
        
        # Step 2: result array for each index
        res = [-1] * n
        
        # Step 3: process each value group
        for val in pos:
            indices = pos[val]
            k = len(indices)
            
            if k == 1:
                continue
            
            for i in range(k):
                curr = indices[i]
                prev = indices[(i - 1) % k]
                next_ = indices[(i + 1) % k]
                
                # circular distance
                d1 = abs(curr - prev)
                d2 = abs(curr - next_)
                
                d1 = min(d1, n - d1)
                d2 = min(d2, n - d2)
                
                res[curr] = min(d1, d2)
        
        # Step 4: answer queries
        return [res[q] for q in queries]