class Solution {
    public long maxProduct(int[] nums) {
        int m1 = Integer.MIN_VALUE;
        int m2 = Integer.MIN_VALUE;

        for(int num : nums){
            if (Math.abs(m1) <= Math.abs(num)){
                m2 = m1;
                m1 = num;
            }else if(Math.abs(m2) < Math.abs(num)){
                m2 = num;
            }
        }

        return (long) Math.abs(100000L * m1 * m2);
    }
}