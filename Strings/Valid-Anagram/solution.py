
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = [0] * 26

        for a, b in zip(s, t):
            freq[ord(a) - ord('a')] += 1
            freq[ord(b) - ord('a')] -= 1

        return all(count == 0 for count in freq)
