class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
          
        n = len(arr)
        rightMax = -1
    
        for i in range(n - 1, -1, -1):
            temp = arr[i]      # Save current element
            arr[i] = rightMax  # Replace with max from right
            rightMax = max(rightMax, temp)  # Update max        
        return arr

    