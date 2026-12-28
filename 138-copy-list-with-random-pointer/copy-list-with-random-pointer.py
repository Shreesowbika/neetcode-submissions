class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        original_head = head

        copy = Node(0)
        copy_head = copy

        copies = {}

        while head:
            copy.next = Node(head.val)
            copies[head] = copy.next
        
            copy = copy.next
            head = head.next

        copy = copy_head.next
        head = original_head

        while head:
            copy.random = copies.get(head.random)
            copy = copy.next
            head = head.next

        return copy_head.next