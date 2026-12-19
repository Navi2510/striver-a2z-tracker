#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}   // a fresh node points nowhere
};

int main() {
    Node* n = new Node(5);
    cout << n->data << " -> " << (n->next == nullptr ? "null" : "node") << "\n";
    return 0;
}
