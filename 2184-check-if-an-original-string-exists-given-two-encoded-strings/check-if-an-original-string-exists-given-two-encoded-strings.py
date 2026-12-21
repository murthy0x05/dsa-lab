class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def numbers(s, i):
            return [(k, int(s[i:k])) for k in range(i + 1, min(i + 3, len(s)) + 1) if s[i:k].isdigit()]

        @cache
        def f(i, j, d):
            if i == n1 and j == n2:
                return d == 0
            if i < n1 and s1[i].isdigit():
                return any(f(k, j, d + v) for k, v in numbers(s1, i))
            if j < n2 and s2[j].isdigit():
                return any(f(i, k, d - v) for k, v in numbers(s2, j))
            if d < 0:
                return i < n1 and f(i + 1, j, d + 1)
            if d > 0:
                return j < n2 and f(i, j + 1, d - 1)
            return i < n1 and j < n2 and s1[i] == s2[j] and f(i + 1, j + 1, 0)

        return f(0, 0, 0)