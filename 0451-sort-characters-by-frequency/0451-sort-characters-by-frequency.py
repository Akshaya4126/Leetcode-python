class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        result = sorted(freq, key=lambda x: freq[x], reverse=True)

        return ''.join(ch * freq[ch] for ch in result)