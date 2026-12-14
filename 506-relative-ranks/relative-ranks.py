class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        ranks = sorted(score, reverse=True)
        matchs = {}
        n = len(score)
        matchs[ranks[0]] = "Gold Medal"
        if n > 1: matchs[ranks[1]] = "Silver Medal"
        if n > 2: matchs[ranks[2]] = "Bronze Medal"
        for i in range(3, n):
            matchs[ranks[i]] = str(i + 1)
        for i, j in enumerate(score):
            score[i] = matchs[j]
        return score