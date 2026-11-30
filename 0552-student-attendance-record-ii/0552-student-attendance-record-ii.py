
class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 10**9 + 7

        # dp[a][l]
        # a = number of absences (0 or 1)
        # l = consecutive late days (0, 1, or 2)

        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1

        for _ in range(n):
            new_dp = [[0] * 3 for _ in range(2)]

            for a in range(2):
                for l in range(3):
                    ways = dp[a][l]

                    if ways == 0:
                        continue

                    # Add P: present
                    new_dp[a][0] = (
                        new_dp[a][0] + ways
                    ) % MOD

                    # Add L: late, if fewer than 2 consecutive L's
                    if l < 2:
                        new_dp[a][l + 1] = (
                            new_dp[a][l + 1] + ways
                        ) % MOD

                    # Add A: absence, if no absence yet
                    if a == 0:
                        new_dp[1][0] = (
                            new_dp[1][0] + ways
                        ) % MOD

            dp = new_dp

        return sum(sum(row) for row in dp) % MOD
