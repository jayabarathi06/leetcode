class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        n=len(image)
        for i in image:
            i.reverse()
        for i in range(n):
            for j in range(n):
                if image[i][j]==1:
                    image[i][j]=0
                else:
                    image[i][j]=1
        return image
