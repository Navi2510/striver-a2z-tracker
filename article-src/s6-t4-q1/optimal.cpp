struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteAllOccurrences(Node* head, int key) {
        Node* temp = head;
        while (temp != nullptr) {
            Node* nextNode = temp->next;          // save before unlinking
            if (temp->data == key) {
                if (temp == head) head = temp->next;         // deleting the head
                if (temp->prev) temp->prev->next = temp->next;
                if (temp->next) temp->next->prev = temp->prev;
                delete temp;
            }
            temp = nextNode;
        }
        return head;
    }
};
