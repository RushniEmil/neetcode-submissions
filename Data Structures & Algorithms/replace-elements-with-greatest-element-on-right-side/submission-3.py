class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # rightMax=-1
        # i=len(arr)-1
        # while i>=0: 
        #     newMax=max(rightMax,arr[i])
        #     arr[i]=rightMax
        #     rightMax=newMax
        #     i-=1
        # return arr

   
        # n = len(arr)
        # rightMax = -1
    
        # for i in range(n - 1, -1, -1):
        #     temp = arr[i]      # Save current element
        #     arr[i] = rightMax  # Replace with max from right
        #     rightMax = max(rightMax, temp)  # Update max
        
        # return arr

        rightMax = -1
        i = len(arr) - 1
    
        while i >= 0:
            temp = arr[i]      # Save current element
            arr[i] = rightMax  # Replace with max from right
            rightMax = max(rightMax, temp)  # Update max
            i -= 1
        
        return arr

    