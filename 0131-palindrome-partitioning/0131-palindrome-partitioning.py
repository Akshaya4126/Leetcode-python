class Solution:
    def partition(self, s):
        result = []

        def backtrack(start, path):
            if start == len(s):
                result.append(path[:])
                return

            for i in range(start, len(s)):
                word = s[start:i+1]

                if word == word[::-1]:
                    path.append(word)
                    backtrack(i+1, path)
                    path.pop()

        backtrack(0, [])
        return result