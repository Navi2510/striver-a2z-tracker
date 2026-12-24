#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* left;
    Node* right;
    Node(int d) : data(d), left(nullptr), right(nullptr) {}
};

// Step 2: nodes gino → har node 1 + left ke + right ke
int countNodes(Node* r) {
    if (!r) return 0;
    return 1 + countNodes(r->left) + countNodes(r->right);
}

// Step 3: leaf = jiska koi child nahi
int leaves(Node* r) {
    if (!r) return 0;
    if (!r->left && !r->right) return 1;
    return leaves(r->left) + leaves(r->right);
}

// Step 4: height = root se sabse door leaf tak levels
int height(Node* r) {
    if (!r) return 0;
    return 1 + max(height(r->left), height(r->right));
}

int main() {
    // Step 1: tree banao (1 → 2, 3; 2 → 4, 5)
    Node* root = new Node(1);
    root->left = new Node(2);
    root->right = new Node(3);
    root->left->left = new Node(4);
    root->left->right = new Node(5);

    cout << "nodes: " << countNodes(root) << "\n";
    cout << "leaves: " << leaves(root) << "\n";
    cout << "height: " << height(root) << "\n";
}
