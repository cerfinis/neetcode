class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        wList = []
        wList2 = []

        for i in range(len(s)):
            wList.append(s[i])  # append it to the first list

        for j in range(len(t)):
            wList2.append(t[j]) # append it to the second list

        if sorted(wList) == sorted(wList2): # sort lists and check if same
            return True
        else:
            return False
