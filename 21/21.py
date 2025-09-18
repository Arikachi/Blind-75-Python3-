class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def print_list(list):
    current = list
    while current:
        print(current.val, end="-->")
        current = current.next
    print("None")

list_1 = [1,2,4]
list_2 = [1,3,5]

dummy1 = ListNode()
dummy2 = ListNode()
current1 = dummy1
current2 = dummy2

for val in list_1:
    current1.next = ListNode(val)
    current1 = current1.next

for val in list_2:
    current2.next = ListNode(val)
    current2 = current2.next

list1 = dummy1.next
list2 = dummy2.next

listsort = ListNode()
currentsort = listsort
current1 = list1
current2 = list2

while current1 or current2:
    if not current1:
        currentsort.next = current2
        current2 = None
    elif not current2:
        currentsort.next = current1
        current1 = None
    else:
        if current1.val <= current2.val:
            if current1.next:
                temp = current1.next
                current1.next = None
                currentsort.next = current1
                currentsort = currentsort.next
                current1 = temp
            else:
                currentsort.next = current1
                currentsort = currentsort.next
                current1 = None
        else:
            if current2.next:
                temp = current2.next
                current2.next = None
                currentsort.next = current2
                currentsort = currentsort.next
                current2 = temp
            else:
                currentsort.next = current2
                currentsort = currentsort.next
                current2 = None

print_list(listsort.next)