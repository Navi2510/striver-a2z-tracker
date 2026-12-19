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
        while (temp != nullptr && temp->next != nullptr) {
            Node* nextNode = temp->next;
            while (nextNode != nullptr && nextNode->data == temp->data) {   // skip equal run
                Node* dup = nextNode;
                nextNode = nextNode->next;
                delete dup;
            }
            temp->next = nextNode;                // link temp to the next different value
            if (nextNode) nextNode->prev = temp;
            temp = temp->next;
        }
        return head;
    }
};
