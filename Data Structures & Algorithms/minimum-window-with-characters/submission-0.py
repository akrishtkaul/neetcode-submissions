class Solution:
    def minWindow(self, s: str, t: str) -> str:
        required = defaultdict(int)
        counter = 0
        minimumLength = float("inf")
        start = 0

        l = 0
        r = 0
        
        for c in t:
            required[c] += 1

        while r < len(s):
            char = s[r]

            if required[char] > 0:
                counter += 1
            
            required[char] -= 1

            while counter == len(t):
                if r - l + 1 < minimumLength:
                    minimumLength = r - l + 1
                    start = l

                required[s[l]] += 1

                if required[s[l]] > 0:
                    counter -= 1

                l += 1

            r += 1

        return "" if minimumLength == float('inf') else s[start:start + minimumLength]
        