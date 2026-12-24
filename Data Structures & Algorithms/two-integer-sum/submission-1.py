class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        we can find the complement needed to get to sum for each num 
        if that complement exists in the input then we return both the idx 
        so we need to store the idx of numbers 
        hashmap for {number - idx}

        iterate over the array 
        find complement 
        if complement in map return both idx 
        else just add to map the num and idx pair
        '''
        
        hm = {} 
        for i,n in enumerate(nums):
            comp = target - n 
            if comp in hm:
                if i < hm[comp]:
                    return [i,hm[comp]]
                else:
                    return [hm[comp],i]
                    

            else:
                hm[n] = i 
        return []