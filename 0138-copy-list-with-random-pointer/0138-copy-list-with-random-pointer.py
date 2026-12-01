class Solution:
    def copyRandomList(self, head):
        if head is None:
            return None

        old = {}
        curr = head

        while curr:
            old[curr] = Node(curr.val)
            curr = curr.next

        curr = head

        while curr:
            old[curr].next = old.get(curr.next)
            old[curr].random = old.get(curr.random)
            curr = curr.next

        return old[head]