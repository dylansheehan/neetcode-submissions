class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        dup = set()
        set_len = 0

        for i in nums:
            dup.add(i)
            set_len +=1
            if set_len != len(dup):
                return True

        return False


    