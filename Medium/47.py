class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def backtrack(path,remaining):
            if not remaining:
                res.append(path)
                return
            for i in range(len(remaining)):
                if i >0 and remaining[i] == remaining [i-1]:
                    continue
                backtrack(path+[remaining[i]],remaining[:i] + remaining[i+1:])
        backtrack([],sorted(nums))
        return res
