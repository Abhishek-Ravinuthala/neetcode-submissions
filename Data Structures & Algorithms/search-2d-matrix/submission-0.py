class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m, n = len(matrix), len(matrix[0])
        l, r = 0, m
        order = []
        for i in range(m):
            for j in range(n):
                order.append(matrix[i][j])
        
        l, r = 0, len(order)-1
        while l<=r:
            mid = l + (r-l)//2
            if target > order[mid]:
                l = mid + 1
            elif target < order[mid]:
                r = mid - 1
            else:
                return True
        return False