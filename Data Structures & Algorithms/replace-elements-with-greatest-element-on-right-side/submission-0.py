class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        lastmax=-1
        i=len(arr)-1
        arr.append(-1)
        while i>=0: 
            print(f"arrofi:{arr[i]} ") 
            print(lastmax)         
            lastmax=max(lastmax,arr[i])
            arr[i]=lastmax
            print(arr[i])
            print(arr)
            i-=1
        print(i)
        arr.pop(0)
        return arr