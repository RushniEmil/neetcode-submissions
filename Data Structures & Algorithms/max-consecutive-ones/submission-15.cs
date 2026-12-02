public class Solution {
    public int FindMaxConsecutiveOnes(int[] nums) {

        int count=0, res=0;
        
            foreach( int num in nums)
            {
                if(num==0)
                    {
                    count=0;           
                    continue;
                   
                    }
            count++;
            res=Math.Max(res,count);
            }       
        return res;
    }
}