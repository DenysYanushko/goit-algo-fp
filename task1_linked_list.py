class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

 
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

   
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next  
            current.next = prev        
            prev = current
            current = next_node

        self.head = prev


    def sort(self):
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if not head or not head.next:
            return head

        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        return self._sorted_merge(left, right)

    def _get_middle(self, head):
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def _sorted_merge(self, left, right):
        if not left:
            return right
        if not right:
            return left

        if left.data <= right.data:
            result = left
            result.next = self._sorted_merge(left.next, right)
        else:
            result = right
            result.next = self._sorted_merge(left, right.next)

        return result


def merge_two_sorted_lists(list1, list2):
    merged = LinkedList()
    merged.head = _merge_nodes(list1.head, list2.head)
    return merged


def _merge_nodes(n1, n2):
    if not n1:
        return n2
    if not n2:
        return n1

    if n1.data <= n2.data:
        n1.next = _merge_nodes(n1.next, n2)
        return n1
    else:
        n2.next = _merge_nodes(n1, n2.next)
        return n2


if __name__ == "__main__":
    list1 = LinkedList()
    for value in [4, 2, 1, 3]:
        list1.append(value)

    print("Початковий список:")
    list1.print_list()

    list1.reverse()
    print("Після реверсування:")
    list1.print_list()

    list1.sort()
    print("Після сортування:")
    list1.print_list()

    list2 = LinkedList()
    for value in [0, 5, 6]:
        list2.append(value)

    merged = merge_two_sorted_lists(list1, list2)
    print("Об'єднаний відсортований список:")
    merged.print_list()
