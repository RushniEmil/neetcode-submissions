public class Solution {
    public int FindMaxConsecutiveOnes(int[] nums) {

        int count=0, res=0;
        
            foreach( int num in nums)
            {
                if(num==1)
                    {
                    count++;
                    }
                else{                    
                    count=0;           
                    continue;
                    }
            res=Math.Max(res,count);
            }       
        return res;
    }
}