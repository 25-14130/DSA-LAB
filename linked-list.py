#Create a class that is used as the basis for the Node object
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
#Insert Node at the Beginning
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
        
#Insert Node at the End
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
#TraverseLinkedList
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next
        
node1 = Node ('Buksan mo by Willie Revillame')
head = node1
traverseLinkedList()
        
#Insert at the Given Node
def insertNodeAtTheGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        prev = head
        
        while(prev.data != node):
            prev = current
            current = current.next
            
            if(current == None):
                print('The node does not Exist')
                return
            
            
    newNode.next = current
    prev.next = newNode
    
node1 = Node ('Buksan mo by Willie Revillame')
head = node1

insertNodeAtTheBeginning('Ale by The Bloomfields')
traverseLinkedList()

insertNodeAtTheBeginning('Multo by Cup of Joe')
traverseLinkedList()

insertNodeAtTheBeginning('Highway 1009 by Enhypen')
traverseLinkedList()

insertNodeAtTheBeginning('Tahanan by Adie')
traverseLinkedList()

insertNodeAtTheBeginning('Tingin by Cup of Joe')
traverseLinkedList()

insertNodeAtTheEnd('Shout Out by Enhypen')
traverseLinkedList()

insertNodeAtTheEnd('Blue by yungkai')
traverseLinkedList()

insertNodeAtTheGivenNode('Saksi Ang Langit by December Avenue', 'Multo by Cup of Joe')
traverseLinkedList()