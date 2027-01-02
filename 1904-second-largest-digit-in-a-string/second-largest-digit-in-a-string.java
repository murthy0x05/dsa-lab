class Solution {
    public int secondHighest(String s) {
        final int N = s.length();

        int l = Integer.MIN_VALUE, sl = l;
        for (int i = 0; i < N; i++) {
            if (s.charAt(i) >= '0' && s.charAt(i) <= '9') {
                if ((s.charAt(i) - '0') == l) {
                    continue;
                } else if ((s.charAt(i) - '0') > l) {
                    sl = l;
                    l = s.charAt(i) - '0';
                } else if ((s.charAt(i) - '0') > sl) {
                    sl = s.charAt(i) - '0';
                }
            }
        }

        if (sl == Integer.MIN_VALUE) {
            return -1;
        }
        return sl;
    }
}