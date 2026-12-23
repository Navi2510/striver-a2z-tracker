struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* removeDuplicates(Node* head) {
        Node* temp = head;

        while (temp != nullptr && temp->next != nullptr) {   // Step 1: har node
            Node* nextNode = temp->next;

            // Step 2: equal values ka run skip
            while (nextNode != nullptr && nextNode->data == temp->data) {
                Node* dup = nextNode;
                nextNode = nextNode->next;
                delete dup;
            }

            temp->next = nextNode;                 // Step 3: agli alag value se jodo
            if (nextNode) nextNode->prev = temp;   // peeche ka link bhi
            temp = temp->next;                     // aage
        }

        return head;
    }
};
