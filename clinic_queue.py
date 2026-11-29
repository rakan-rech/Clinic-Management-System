from node import Node

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,patinent):
        new_node = Node(patinent) 
        if self.front is None:
            self.front = new_node
            self.rear = new_node
        
        else:
            self.rear.next = new_node
            self.rear = new_node
    def dequeue(self):
        if self.front is None:
            return None

        removed_patinent = self.front.patinent
        self.front = self.front.next
        if self.front is None:
            self.rear = None

        return removed_patinent    

    def display_queue(self):
        current = self.front

        if current is None:
            print("Queue is empty")
            return

        while current is not None:
            current.patinent.display_info()
            current = current.next
    def is_empty(self):
        return self.front is None

    def queue_front(self,patinent):
        new_node = Node(patinent)
        if self.front is None:
            self.front = new_node
            self.rear = new_node

        else:
            new_node.next = self.front
            self.front = new_node    

    def remove_patient(self,patient_id):
        current = self.front
        previous = None
        while current is not None:
            if current.patinent.patient_id == patient_id:
                if previous is None:
                    self.front = current.next

                else:
                    previous.next = current.next

                if current == self.rear:
                    self.rear = previous

                if  self.front is None:
                    self.rear = None

                return True

            previous = current
            current = current.next

        return False                          