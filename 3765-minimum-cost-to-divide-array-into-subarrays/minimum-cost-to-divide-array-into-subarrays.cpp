class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int N = nums.size();
        vector<long long> P(N + 1, 0), Cp(N + 1, 0);
        for (int i = 0; i < N; i++) {
            P[i + 1] = P[i] + nums[i];
            Cp[i + 1] = Cp[i] + cost[i];
        }

        // dp[l] = min cost to divide nums[l..N-1]
        vector<long long> dp(N + 1, LLONG_MAX);
        dp[N] = 0;

        for (int l = N - 1; l >= 0; l--) {
            for (int r = l; r < N; r++) {
                long long c = P[r + 1] * (Cp[r + 1] - Cp[l]) + (long long)k * (Cp[N] - Cp[l]);
                dp[l] = min(dp[l], dp[r + 1] + c);
            }
        }

        return dp[0];
    }
};