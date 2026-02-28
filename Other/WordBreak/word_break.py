class Solution:
    def solution(self, s: str, wordDict: list[str]) -> int:
        t = {}

        for word in wordDict:
            r = t
            for c in word:
                r[c] = r.get(c, {})
                r = r[c]
            r["end"] = r.get("end", 0) + 1

        f = 0

        def dfs(j, total):
            nonlocal f

            if j == len(s):
                f += total
                return

            r = t
            w = ""
            for i in range(j, len(s)):
                c = s[i]
                w = w + c

                if c not in r:
                    return

                r = r[c]

                if "end" in r:
                    x = r["end"]
                    if total * x > 0:
                        r["end"] -= 1
                        dfs(i + 1, total * x)
                        r["end"] += 1

        dfs(0, 1)
        return f
