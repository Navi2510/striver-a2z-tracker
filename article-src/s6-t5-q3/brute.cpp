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

            // Step 1: har value collect
            for (Node* c = h; c; c = c->child) vals.push_back(c->data);

        sort(vals.begin(), vals.end());   // Step 2: sort
        Node dummy(-1);
        Node* t = &dummy;

        for (int v : vals) {   // Step 3: nayi child-list
            t->child = new Node(v);
            t = t->child;
        }

        return dummy.child;
    }
};
