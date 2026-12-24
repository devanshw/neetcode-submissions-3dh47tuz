class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        all anagrams have the same char freq counts 
        find the char freq count for all the chars then group them 
        key would be (char freq count) and value would be list of all the strings that gave us this count 
        but map cant be a key cause its mutable 
        so we make an array [0]*26 and for every alphabet we increment its idx
        '''
        from collections import defaultdict
        hm = defaultdict(list)
        for s in strs:
            char_arr = [0]*26
            for c in s:
                i = ord(c) - ord("a")
                char_arr[i] += 1
            
            hm[tuple(char_arr)].append(s)
        
        return list(hm.values())


        