def solution(info, n, m):
    INF = float('inf')
    dp = [INF] * m      # dp[j]: B 흔적이 j일 때 A 흔적의 최솟값
    dp[0] = 0

    for a, b in info:
        new = [INF] * m
        for j in range(m):
            if dp[j] == INF:
                continue
            # A가 훔침: A 흔적만 증가
            new[j] = min(new[j], dp[j] + a)
            # B가 훔침: B 흔적만 증가 (m 미만일 때만)
            if j + b < m:
                new[j + b] = min(new[j + b], dp[j])
        dp = new

    answer = min(dp)
    return answer if answer < n else -1