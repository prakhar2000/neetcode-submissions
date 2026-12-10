class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a,b)-> Integer.compare(a[0], b[0]));

        int c=0;
        int i=0;

        for(int j=1; j< intervals.length; j++){
            if(intervals[j][0]<intervals[i][1]){
                c++;
                if(intervals[j][1]<intervals[i][1]){
                    i=j;
                }
            }else{
                i=j;
            }
        }
        return c;
    }
}
