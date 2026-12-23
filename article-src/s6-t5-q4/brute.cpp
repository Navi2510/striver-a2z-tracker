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
        for (Node* t = head; t; t = t->next) copy[t] = new Node(t->val);
        for (Node* t = head; t; t = t->next) {
            copy[t]->next = copy[t->next];       // Step 2: copy ka next = next ki copy
            copy[t]->random = copy[t->random];   // copy ka random = random ki copy
        }

        return copy[head];   // Step 3
    }
};
