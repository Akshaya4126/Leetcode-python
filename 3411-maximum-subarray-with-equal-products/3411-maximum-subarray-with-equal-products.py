class Solution:
    def maxLength(self, nums: List[int]) -> int:
        ans = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                product = 1
                gcd = nums[i]

                for k in range(i, j + 1):
                    product *= nums[k]
                    gcd = math.gcd(gcd, nums[k])

                lcm = 1
                for k in range(i, j + 1):
                    lcm = math.lcm(lcm, nums[k])

                if product == gcd * lcm:
                    ans = max(ans, j - i + 1)

        return ans