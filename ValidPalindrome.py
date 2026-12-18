class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=[]
        for c in s:
            if c.isalnum():
                st.append(c.lower())
        st=''.join(st)
        left=0
        right=len(st)-1
        while left<right:
            if st[left]!=st[right]:
                return False
            left+=1
            right-=1

        return True