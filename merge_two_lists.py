# merge_two_lists.py


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    
    dummy = ListNode()
    tail = dummy
    
    # Loop while both lists still have nodes to compare
    while list1 and list2:
        if list1.val < list2.val:
            tail.next = list1     
            list1 = list1.next    
        else:
            tail.next = list2     
            list2 = list2.next    
            
        tail = tail.next          
        
    
    if list1:
        tail.next = list1
    elif list2:
        tail.next = list2
        
   
    return dummy.next


def build_linked_list(arr):
    if not arr: return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def print_linked_list(head):
    elements = []
    while head:
        elements.append(head.val)
        head = head.next
    print(elements)

if __name__ == "__main__":
    
    l1 = build_linked_list([1, 2, 4])
    l2 = build_linked_list([1, 3, 4])
    
    merged_head = mergeTwoLists(l1, l2)
    print("Merged Result List:")
    print_linked_list(merged_head)  
