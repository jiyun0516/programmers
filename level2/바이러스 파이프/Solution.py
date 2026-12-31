def solution(n, infection, edges, k):
    # graph[type][node] = type 파이프로 연결된 이웃 목록
    graph = [[[] for _ in range(n + 1)] for _ in range(4)]
    for x, y, t in edges:
        graph[t][x].append(y)
        graph[t][y].append(x)

    def spread(infected, t):
        """t 종류 파이프를 열었을 때의 새로운 감염 집합"""
        result = set(infected)
        stack = list(infected)
        while stack:
            cur = stack.pop()
            for nxt in graph[t][cur]:
                if nxt not in result:
                    result.add(nxt)
                    stack.append(nxt)
        return result

    answer = 1

    def dfs(infected, count, prev):
        nonlocal answer
        answer = max(answer, len(infected))

        if count == k or answer == n:
            return

        for t in range(1, 4):
            if t == prev:  # 같은 종류를 연속으로 여는 것은 무의미
                continue
            new_infected = spread(infected, t)
            if len(new_infected) == len(infected):  # 변화가 없으면 낭비
                continue
            dfs(new_infected, count + 1, t)

    dfs({infection}, 0, 0)
    return answer