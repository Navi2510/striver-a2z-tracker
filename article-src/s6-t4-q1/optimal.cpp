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

        while (temp != nullptr) {          // Step 1: har node
            Node* nextNode = temp->next;   // unlink se pehle aage ka raasta save

            if (temp->data == key) {                             // Step 2: key mila → hatao
                if (temp == head) head = temp->next;             // head tha → head aage
                if (temp->prev != nullptr) temp->prev->next = temp->next;   // peeche wala aage ko
                if (temp->next != nullptr) temp->next->prev = temp->prev;   // aage wala peeche ko
                delete temp;
            }

            temp = nextNode;   // Step 3: aage
        }

        return head;
    }
};
