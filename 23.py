# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def print_list(head):
    current = head
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

# Helper: build linked list from Python list
def build_linked_list(values):
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

# Example input
lists = [
    [1,4,5],
    [1,3,4],
    [2,6]
]

# Convert each Python list to a linked list
lists = [build_linked_list(data) for data in lists]

listsort = ListNode()
currentsort = listsort

consider_list = lists[:]

while any(consider_list):
    min_val, min_index = min((node.val, i) for i, node in enumerate(consider_list) if node)
    if consider_list[min_index].next:
        temp = consider_list[min_index].next
        consider_list[min_index].next = None
        currentsort.next = consider_list[min_index]
        currentsort = currentsort.next
        consider_list[min_index] = temp
    else:
        currentsort.next = consider_list[min_index]
        currentsort = currentsort.next
        consider_list[min_index] = None
        
print_list(listsort.next)