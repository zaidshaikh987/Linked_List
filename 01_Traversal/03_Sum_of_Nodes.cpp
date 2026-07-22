/**
 * Problem: Sum of Nodes
 * Pattern: Traversal
 * 
 * Approach:
 * Traverse the linked list while maintaining a running sum of all node values.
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
    int sumOfNodes(ListNode* head) {
        int sum = 0;
        ListNode* curr = head;
        while (curr != nullptr) {
            sum += curr->val;
            curr = curr->next;
        }
        return sum;
    }
};
