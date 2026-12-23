class Node:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next
class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def add(self, val):
        val = Node(val)
        if self.tail:
            self.tail.next = val
            val.next = self.head
            self.tail = val
        else:
            self.head = val
            self.tail = val
            self.tail.next = self.head
class Solution:

    def __init__(self, nums: list[int]):
        self.freq = {}
        for idx, num in enumerate(nums):
            if num not in self.freq:
                self.freq[num] = CircularLinkedList()
            self.freq[num].add(idx)

    def pick(self, target: int) -> int:
        tmp = self.freq[target].head.val
        self.freq[target].head = self.freq[target].head.next
        return tmp


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)