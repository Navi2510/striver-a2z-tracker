struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteHead(Node* head) {
        if (head == nullptr || head->next == nullptr) {   // 0/1 node → khaali
            delete head;
            return nullptr;
        }

        Node* newHead = head->next;   // Step 1: dusra node naya head
        newHead->prev = nullptr;      // uske peeche kuch nahi
        delete head;                  // purana head alag/free
        return newHead;
    }
};
