struct Node {
    int val;
    Node* next;
    Node* random;
    Node(int v) : val(v), next(nullptr), random(nullptr) {}
};

class Solution {
public:
    Node* copyRandomList(Node* head) {
        unordered_map<Node*, Node*> copy;
        copy[nullptr] = nullptr;

        // Step 1: har original ki copy map me
        Node* temp = head;
        while (temp != nullptr) {
            copy[temp] = new Node(temp->val);
            temp = temp->next;
        }
        temp = head;
        while (temp != nullptr) {
            copy[temp]->next = copy[temp->next];       // Step 2: copy ka next = next ki copy
            copy[temp]->random = copy[temp->random];   // copy ka random = random ki copy
            temp = temp->next;
        }

        return copy[head];   // Step 3
    }
};
