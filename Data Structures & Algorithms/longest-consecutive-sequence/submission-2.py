class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # if not nums:
        #     return 0

        # # //using sorted nlogn
        
        # nums.sort()
        # c=1
        # longest=1

        # for i in range(len(nums)-1):
        #     if nums[i+1]==nums[i]:
        #         continue
        #     elif nums[i+1]-nums[i]==1:
        #         c+=1
        #         longest= max(longest, c)
        #     else:
        #         c=1    

        # return longest    
        num_set= set(nums)
        longest=0

        for num in num_set:
            if num-1 not in num_set:
                currN= num  
                leng=1

                while currN+1 in num_set:
                    leng+=1
                    currN+=1
                longest= max(longest, leng)    
        
        return longest
                      

