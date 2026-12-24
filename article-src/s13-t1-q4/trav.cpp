#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* left;
    Node* right;
    Node(int d) : data(d), left(nullptr), right(nullptr) {}
};

// Step 1: preorder → Root, Left, Right
void pre(Node* r, vector<int>& out) {
    if (!r) return;
    out.push_back(r->data);
    pre(r->left, out);
    pre(r->right, out);
}

// Step 2: inorder → Left, Root, Right
void in(Node* r, vector<int>& out) {
    if (!r) return;
    in(r->left, out);
    out.push_back(r->data);
    in(r->right, out);
}

// Step 3: postorder → Left, Right, Root
void post(Node* r, vector<int>& out) {
    if (!r) return;
    post(r->left, out);
    post(r->right, out);
    out.push_back(r->data);
}

// Step 4: level order → queue se level by level
vector<int> level(Node* r) {
    vector<int> out;
    queue<Node*> q;
    q.push(r);
    while (!q.empty()) {
        Node* n = q.front();
        q.pop();
        out.push_back(n->data);
        if (n->left) q.push(n->left);
        if (n->right) q.push(n->right);
    }
    return out;
}

string show(const vector<int>& v) {
    string s = "[";
    for (size_t i = 0; i < v.size(); i++) s += (i ? ", " : "") + to_string(v[i]);
    return s + "]";
}

int main() {
    Node* root = new Node(1);
    root->left = new Node(2);
    root->right = new Node(3);
    root->left->left = new Node(4);
    root->left->right = new Node(5);
    root->right->right = new Node(6);

    vector<int> a, b, c;
    pre(root, a);
    in(root, b);
    post(root, c);
    cout << "preorder: " << show(a) << "\n";
    cout << "inorder: " << show(b) << "\n";
    cout << "postorder: " << show(c) << "\n";
    cout << "level order: " << show(level(root)) << "\n";
}
