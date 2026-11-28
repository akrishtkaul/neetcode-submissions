class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = defaultdict(int)
        l = 0
        r = 0
        maxLength = 0
        length = 0  
        
        while r < len(s):
	
            hm[s[r]] += 1

            if (r - l + 1) - max(hm.values()) <= k:
                r += 1
                length += 1
            else:
                while (r - l + 1) - max(hm.values()) > k:
                    hm[s[l]] -= 1
                    l += 1
                
                length = r - l + 1
                r += 1
                
            maxLength = max(length, maxLength)
                
        return maxLength

        