
class Solution:

  def diffByOne(self, a: str, b: str) -> bool:
    diff = 0
    for c1, c2 in zip(a, b):
      if c1 != c2:
        diff += 1
      if diff > 1:
        return False
    return diff == 1

  def ladderLength(
      self, beginWord: str, endWord: str, wordList: List[str]
  ) -> int:
    if endWord not in wordList:
      return 0

    all_words = list(wordList)
    if beginWord not in all_words:
      all_words.append(beginWord)

    n = len(all_words)
    adj = [[] for _ in range(n)]

    for i in range(n):
      for j in range(i + 1, n):
        if self.diffByOne(all_words[i], all_words[j]):
          adj[i].append(j)
          adj[j].append(i)

    start_idx = all_words.index(beginWord)
    end_idx = all_words.index(endWord)

    q = deque([start_idx])
    vis = [False] * n
    vis[start_idx] = True
    steps = 1

    while q:
      size = len(q)
      for _ in range(size):
        curr = q.popleft()
        if curr == end_idx:
          return steps
        for nei in adj[curr]:
          if not vis[nei]:
            vis[nei] = True
            q.append(nei)
      steps += 1

    return 0