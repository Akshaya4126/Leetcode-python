class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)

        @lru_cache(None)
        def solve(start):
            if start == len(s):
                return [""]

            result = []

            for end in range(start + 1, len(s) + 1):
                word = s[start:end]

                if word in words:
                    for rest in solve(end):
                        result.append(word + (" " + rest if rest else ""))

            return result

        return solve(0)