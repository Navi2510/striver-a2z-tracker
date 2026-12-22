struct Node {
    int data;
    Node* next;
    Node* child;
    Node(int d) : data(d), next(nullptr), child(nullptr) {}
};

class Solution {
public:
    Node* flatten(Node* root) {
        vector<int> vals;
        for (Node* h = root; h; h = h->next)
            for (Node* c = h; c; c = c->child) vals.push_back(c->data);   // Step 1: har value collect
        sort(vals.begin(), vals.end());   // Step 2: sort
        Node dummy(-1);
        Node* t = &dummy;
        for (int v : vals) { t->child = new Node(v); t = t->child; }   // Step 3: nayi child-list
        return dummy.child;
    }
};
