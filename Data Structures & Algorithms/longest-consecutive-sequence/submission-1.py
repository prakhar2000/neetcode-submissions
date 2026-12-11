class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        # //using sorted nlogn
        
        nums.sort()
        c=1
        longest=1

        for i in range(len(nums)-1):
            if nums[i+1]==nums[i]:
                continue
            elif nums[i+1]-nums[i]==1:
                c+=1
                longest= max(longest, c)
            else:
                c=1    

        return longest        

