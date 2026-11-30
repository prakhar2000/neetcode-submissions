class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {

        // 1--2,4
        //    2--3
        //    3--4
        //    4--
        List<List<Pair<Integer,Integer>>> l = new ArrayList<>();
        for (int i = 0; i <= n; i++) {
            l.add(new ArrayList<>());
        }

        for (int[] edge: times){
            l.get(edge[0]).add(new Pair<>(edge[1], edge[2]));
        }


        int[] minTime= new int[n+1];
        Arrays.fill(minTime, Integer.MAX_VALUE);
        minTime[k]=0;

        PriorityQueue<Pair<Integer,Integer>> pq= new PriorityQueue<>((a,b)-> a.getKey()-b.getKey());

        pq.offer(new Pair<>(0, k));

        while(!pq.isEmpty()){
            Pair<Integer, Integer> curr= pq.poll();

            int time= curr.getKey();
            int node= curr.getValue();

            if(time> minTime[node])continue;

            for(Pair<Integer, Integer> nei: l.get(node)){
                int nextNode= nei.getKey();
                int nextTime= time+ nei.getValue();

                if(nextTime< minTime[nextNode]){
                    minTime[nextNode]= nextTime;
                    pq.offer(new Pair<>(nextTime, nextNode));
                }
            }
        }
int maxTime = 0;
        for (int i = 1; i <= n; i++) {
            if (minTime[i] == Integer.MAX_VALUE) return -1;
            maxTime = Math.max(maxTime, minTime[i]);
        }
        return maxTime;

    }
}
