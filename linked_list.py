from node import Node

class Linkedlist:
    def __init__(self):
        self.head = None
        self.tail = None    
# داله الاضافة
    def add_patinent(self,patinent):
        new_node = Node(patinent)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
# داله العرض
    def display_patinent(self):
        current = self.head
        if current is None :
            print("No patinent found!!")
            return
        while current is not None:
            current.patinent.display_info()
            current = current.next       
# داله البحث
    def serch_patinent(self,patient_id):
        current = self.head 
        while current is not None:
            if current.patinent.patient_id == patient_id:
              return current.patinent
            current = current.next
        return None        
#   داله الحذف
    def delete_patinent(self,patient_id ):
        if self.head is None:
            return False
        
        if self.head.patinent.patient_id == patient_id:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        current = self.head
        while current.next is not None and current.next.patinent.patient_id != patient_id:
            current = current.next
        
        if current.next is None:
            return False

        deleted_node = current.next
        current.next = deleted_node.next

        if deleted_node is self.tail:
            self.tail = current

        return True        