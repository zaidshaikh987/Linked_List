/**
 * Problem: Find Maximum Node
 * Pattern: Traversal
 * 
 * Approach:
 * Maintain a 'max_val' variable initialized to a very small number (or the first node's value). Traverse the list and update 'max_val' if a larger value is found.
 * 
 * Time Complexity: O(N)
 * Space Complexity: O(1)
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
    int findMaxNode(ListNode* head) {
        if (!head) return -1; // Assuming list contains positive integers or we handle empty list differently
        int max_val = head->val;
        ListNode* curr = head->next;
        while (curr != nullptr) {
            if (curr->val > max_val) {
                max_val = curr->val;
            }
            curr = curr->next;
        }
        return max_val;
    }
};
