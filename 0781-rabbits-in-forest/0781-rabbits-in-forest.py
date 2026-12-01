class Solution:
    def numRabbits(self, answers):
        count = {}

        for i in answers:
            count[i] = count.get(i, 0) + 1

        result = 0

        for key, value in count.items():
            group = key + 1
            result += ((value + group - 1) // group) * group

        return result