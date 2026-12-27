class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        l=[[1]]
        while numRows>1:
            l1=[1]
            for i in range(1,len(l[-1])):
                l1.append(l[-1][i-1]+l[-1][i])
            l1.append(1)
            l.append(l1)
            numRows-=1
        return l

