/**
 * Problem: Print Reverse (without changing list)
 * Pattern: Traversal / Recursion Intuition
 * 
 * Approach:
 * Use recursion. First, make the recursive call to `printReverse(curr->next)`, and then print the current node's value after the recursive call returns.
 * 
 * Time Complexity: O(N)
 * Space Complexity: O(N) due to call stack
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

class Solution {
public:
    void printReverse(ListNode* head) {
        if (head == nullptr) return;
        printReverse(head->next);
        cout << head->val << " ";
    }
};
