#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;      // node ki value
    Node* left;    // left child ka pointer (nahi ho to nullptr)
    Node* right;   // right child ka pointer

    Node(int val) {
        data = val;
        left = right = nullptr;
    }
};

int main() {
    // Step 1: root banao (heap pe new se)
    Node* root = new Node(1);

    // Step 2: children jodo → pointer set karo
    root->left = new Node(2);
    root->right = new Node(3);

    // Step 3: 2 ka right child 5
    root->left->right = new Node(5);

    cout << "root: " << root->data << "\n";
    cout << "root.left: " << root->left->data << ", root.right: " << root->right->data << "\n";
    cout << "root.left.left: " << (root->left->left == nullptr ? "null" : to_string(root->left->left->data)) << "\n";
    cout << "root.left.right: " << root->left->right->data << "\n";
}
