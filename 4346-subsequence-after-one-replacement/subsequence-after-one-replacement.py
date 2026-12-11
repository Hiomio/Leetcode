class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        without_replacement = 0
        with_replacement = 0

        for c in t:
            next_without = without_replacement
            if without_replacement < n and s[without_replacement] == c:
                next_without += 1

            next_with = with_replacement
            if with_replacement < n and s[with_replacement] == c:
                next_with += 1
            if without_replacement < n:
                next_with = max(next_with, without_replacement + 1)

            without_replacement = next_without
            with_replacement = next_with

        return with_replacement == n