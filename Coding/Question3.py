# Coding Q3 - Generate All Permutations of a String

# Problem Statement
# Given a string s of distinct lowercase characters, return a list of all possible permutations of s.
# You must implement the permutation generation from scratch using backtracking.
# Use of any built-in permutation library functions (e.g., itertools.permutations) is NOT allowed.
# The output list may be returned in any order.

# Constraints
# •	1 <= s.length <= 8
# •	All characters in s are distinct lowercase English letters
# •	Expected time complexity: O(n × n!)

# Open Test Cases (Visible to Candidate)
# Input:  s = "abc"
# Output: ["abc","acb","bac","bca","cab","cba"]  (any order)
 
# Input:  s = "ab"
# Output: ["ab","ba"]  (any order)

    
def permutations(s):
    result=[]
    chars=[]
    for ch in s:
        chars.append(ch)
        
    def backtracking(index):
        if index ==len(chars):
            word=""
            for ch in chars:
                word+=ch
            result.append(word)
            return
        i=index
        while i<len(chars):
            chars[index], chars[i] = chars[i], chars[index]
            backtracking(index+1)
            chars[index], chars[i] = chars[i], chars[index]
            i+=1
             
    backtracking(0)
    return result
    
s=input()
print(permutations(s))
