class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)
        sign = 1
        num = 0

        while i < n and s[i] == ' ':
            i += 1

        if i < n and s[i] in '+-':
            sign = -1 if s[i] == '-' else 1
            i += 1

        while i < n and s[i].isdigit():
            num = num * 10 + int(s[i])

            if sign * num >= 2**31 - 1:
                return 2**31 - 1

            if sign * num <= -2**31:
                return -2**31

            i += 1

        return sign * num
