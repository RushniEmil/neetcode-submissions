public class Solution {
    public int FindMaxConsecutiveOnes(int[] nums) {

        int count=0, res=0;
        
            foreach( int num in nums)
            {
                count=num==0?0:count+1;               
                res=Math.Max(res,count);
            }       
        return res;
    }
}