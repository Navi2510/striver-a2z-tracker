#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* left;
    Node* right;
    Node(int d) : data(d), left(nullptr), right(nullptr) {}
};

// Step 1: insert → chhota left, bada right
Node* insert(Node* root, int x) {
    if (!root) return new Node(x);
    if (x < root->data) root->left = insert(root->left, x);
    else root->right = insert(root->right, x);
    return root;
}

// Step 2: search → har step pe ek hi taraf jao
bool search(Node* root, int x) {
    while (root && root->data != x) root = x < root->data ? root->left : root->right;
    return root != nullptr;
}

// Step 3: inorder of a BST = sorted order
void inorder(Node* r, vector<int>& out) {
    if (!r) return;
    inorder(r->left, out);
    out.push_back(r->data);
    inorder(r->right, out);
}

int main() {
    Node* root = nullptr;
    for (int x : {8, 3, 10, 1, 6, 14, 4, 7}) root = insert(root, x);

    vector<int> out;
    inorder(root, out);
    cout << "inorder: [";
    for (size_t i = 0; i < out.size(); i++) cout << (i ? ", " : "") << out[i];
    cout << "]\n";
    cout << "search 6: " << (search(root, 6) ? "true" : "false") << "\n";
    cout << "search 5: " << (search(root, 5) ? "true" : "false") << "\n";
}
