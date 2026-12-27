class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        m=[[0]*len(matrix) for _ in range(len(matrix))]
        
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                m[j][len(matrix)-1-i]=matrix[i][j]
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                matrix[i][j]=m[i][j]

        