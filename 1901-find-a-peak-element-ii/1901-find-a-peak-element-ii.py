class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        m, n = len(mat), len(mat[0])
        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0
            for r in range(1, m):
                if mat[r][mid] > mat[max_row][mid]:
                    max_row = r

            curr = mat[max_row][mid]
            left_val = mat[max_row][mid - 1] if mid - 1 >= 0 else -1
            right_val = mat[max_row][mid + 1] if mid + 1 < n else -1

            if curr > left_val and curr > right_val:
                return [max_row, mid]
            elif right_val > curr:
                left = mid + 1
            else:
                right = mid - 1

        return [-1, -1]