/**
 * Problem: Reverse First K Nodes
 * Pattern: 04_Pointer_Manipulation
 * 
 * Approach:
 * To be implemented.
 * 
 * Time Complexity: O(K)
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
    ListNode* reverseFirstK(ListNode* head, int k) {
        // TODO
        return head;
    }
};
