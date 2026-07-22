/**
 * Problem: Find Minimum Node
 * Pattern: Traversal
 * 
 * Approach:
 * Similar to finding the maximum, maintain a 'min_val' and update it during traversal if a smaller value is encountered.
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
    int findMinNode(ListNode* head) {
        if (!head) return -1;
        int min_val = head->val;
        ListNode* curr = head->next;
        while (curr != nullptr) {
            if (curr->val < min_val) {
                min_val = curr->val;
            }
            curr = curr->next;
        }
        return min_val;
    }
};
