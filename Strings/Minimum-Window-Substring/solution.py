from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        freq = Counter(t)
        required = len(t)
        left = 0
        start = 0
        min_length = float('inf')

        for right, ch in enumerate(s):
            if freq[ch] > 0:
                required -= 1

            freq[ch] -= 1

            while required == 0:
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    start = left

                freq[s[left]] += 1

                if freq[s[left]] > 0:
                    required += 1

                left += 1

        return "" if min_length == float('inf') else s[start:start + min_length]
