from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        lookup = set()
        current = head

        while current:
            if current in lookup:
                return current
            lookup.add(current)
            current = current.next

        return None


def create_linked_list(values, pos):
    """
    values: list of node values
    pos: index where tail connects (-1 for no cycle)
    """
    if not values:
        return None

    nodes = [ListNode(val) for val in values]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos != -1:
        nodes[-1].next = nodes[pos]

    return nodes[0]


values = [3, 2, 0, -4]
pos = 1

head = create_linked_list(values, pos)

solution = Solution()
cycle_node = solution.detectCycle(head)

if cycle_node:
    print(f"Tail connects to node with value: {cycle_node.val}")
else:
    print("No cycle detected")
