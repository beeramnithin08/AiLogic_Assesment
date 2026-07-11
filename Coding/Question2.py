# Coding Q2 - Minimum Window Substring

# Problem Statement
# Given two strings s and t, return the shortest contiguous substring of s that contains all characters of t including duplicates.
# If no such substring exists, return an empty string "". The answer is guaranteed to be unique when it exists.

# Constraints
# •	1 <= s.length <= 10^5
# •	1 <= t.length <= 10^5
# •	s and t consist of uppercase and lowercase English letters only
# •	Expected time complexity: O(|s| + |t|)

# Open Test Cases (Visible to Candidate)
# Input:  s = "ADOBECODEBANC",  t = "ABC"
# Output: "BANC"
 
# Input:  s = "a",  t = "a"
# Output: "a"

def MinimumWindow(s,t):
    if len(s)==0 or len(t)==0:
        return ""
    need = {}
    for ch in t:
        if ch in need:
            need[ch]+=1
        else:
            need[ch]=1
        
    left = 0
    count = len(t)
    
    min_len = len(s)+1
    start = 0
    
    for right in range(len(s)):
        ch=s[right]
        
        if ch in need:
            if need[ch] > 0:
                count  -=1;
            need[ch] -=1
        else:
            need[ch] = -1
            
        while count==0:
            window = right - left +1
            if(window<min_len):
                min_len=window
                start = left
            
            left_char = s[left]
            need[left_char] +=1
            
            if(need[left_char]) > 0:
                count+=1
            left+=1
    if min_len == len(s)+1:
        return ""
    
    return s[start:start + min_len]
                
    
s=input()
t=input()
print(MinimumWindow(s,t))