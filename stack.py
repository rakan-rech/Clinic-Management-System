from node import Node

class Stack:
    def __init__(self):
        self.top = None

    def push(self, patinent):
        new_node = Node(patinent)

        if self.top is None:
            self.top = new_node

        else:
            new_node.next = self.top
            self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        
        removed_patinent = self.top.patinent
        self.top = self.top.next
        return removed_patinent               

    def display_stack(self):
        current = self.top

        if current is None:
            print("Stack is empty!!")
            return

        while current is not None:
            current.patinent.display_info()
            current = current.next

    def is_empty(self):
        return self.top is None 

    def remove_patient(self, patient_id):
        current = self.top
        previous = None

        while current is not None:
            
            if current.patinent.patient_id == patient_id:

                if previous is None:
                    self.top = current.next

                else:
                    previous.next = current.next

                return True

            previous = current
            current = current.next
        
        return False    
                           