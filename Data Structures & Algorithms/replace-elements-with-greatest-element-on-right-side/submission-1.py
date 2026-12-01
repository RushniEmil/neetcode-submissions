class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        rightMax=-1
        i=len(arr)-1
        while i>=0: 
            newMax=max(rightMax,arr[i])
            arr[i]=rightMax
            rightMax=newMax
            i-=1
        return arr