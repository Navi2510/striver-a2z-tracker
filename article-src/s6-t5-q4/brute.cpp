struct Node {
    int val;
    Node* next;
    Node* random;
    Node(int v) : val(v), next(nullptr), random(nullptr) {}
};

class Solution {
public:
    Node* copyRandomList(Node* head) {
        unordered_map<Node*, Node*> copy;         // original -> its copy
        copy[nullptr] = nullptr;
        for (Node* t = head; t; t = t->next) copy[t] = new Node(t->val);
        for (Node* t = head; t; t = t->next) {
            copy[t]->next = copy[t->next];
            copy[t]->random = copy[t->random];
        }
        return copy[head];
    }
};
