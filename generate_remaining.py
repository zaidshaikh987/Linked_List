import os

def create_file(directory, filename, content):
    filepath = os.path.join(directory, filename)
    with open(filepath, 'w') as f:
        f.write(content)

boilerplate = """/**
 * Problem: {problem_name}
 * Pattern: {pattern_name}
 * 
 * Approach:
 * {approach}
 * 
 * Time Complexity: {tc}
 * Space Complexity: {sc}
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {{
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {{}}
    ListNode(int x) : val(x), next(nullptr) {{}}
    ListNode(int x, ListNode *next) : val(x), next(next) {{}}
}};

class Solution {{
public:
{solution}
}};
"""

base_dir = "C:\\Users\\MD.ZAID SHAIKH\\Documents\\Linked_List"
dirs = [
    (base_dir + "\\04_Pointer_Manipulation", "Pointer Manipulation"),
    (base_dir + "\\05_Fast_Slow_Pointers", "Fast/Slow Pointers"),
    (base_dir + "\\06_Multiple_Lists", "Multiple Lists"),
    (base_dir + "\\07_HashMap_and_Nodes", "HashMap + Nodes"),
    (base_dir + "\\08_Recursion", "Recursion"),
    (base_dir + "\\09_Advanced_Patterns", "Advanced Patterns"),
    (base_dir + "\\10_Hard_Interviews", "Hard Interviews")
]

problems = {
    dirs[0][0]: [
        ("19_Reverse_Linked_List.cpp", "Reverse Linked List", "Reverse links using prev, curr, next pointers.", "O(N)", "O(1)", "    ListNode* reverseList(ListNode* head) {\n        ListNode* prev = nullptr;\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            ListNode* nextNode = curr->next;\n            curr->next = prev;\n            prev = curr;\n            curr = nextNode;\n        }\n        return prev;\n    }"),
        ("20_Reverse_First_K_Nodes.cpp", "Reverse First K Nodes", "To be implemented.", "O(K)", "O(1)", "    ListNode* reverseFirstK(ListNode* head, int k) {\n        // TODO\n        return head;\n    }"),
        ("21_Reverse_Between_Positions.cpp", "Reverse Between Positions", "To be implemented.", "O(N)", "O(1)", "    ListNode* reverseBetween(ListNode* head, int left, int right) {\n        // TODO\n        return head;\n    }"),
        ("22_Swap_Adjacent_Nodes.cpp", "Swap Adjacent Nodes", "To be implemented.", "O(N)", "O(1)", "    ListNode* swapPairs(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("23_Pairwise_Swap.cpp", "Pairwise Swap", "To be implemented.", "O(N)", "O(1)", "    ListNode* pairwiseSwap(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("24_Rotate_Linked_List.cpp", "Rotate Linked List", "To be implemented.", "O(N)", "O(1)", "    ListNode* rotateRight(ListNode* head, int k) {\n        // TODO\n        return head;\n    }")
    ],
    dirs[1][0]: [
        ("25_Find_Middle_Node.cpp", "Find Middle Node", "Use slow (1 step) and fast (2 steps) pointers.", "O(N)", "O(1)", "    ListNode* middleNode(ListNode* head) {\n        ListNode* slow = head;\n        ListNode* fast = head;\n        while (fast != nullptr && fast->next != nullptr) {\n            slow = slow->next;\n            fast = fast->next->next;\n        }\n        return slow;\n    }"),
        ("26_Find_Length_Using_Slow_Fast.cpp", "Find Length", "To be implemented.", "O(N)", "O(1)", "    int findLength(ListNode* head) {\n        // TODO\n        return 0;\n    }"),
        ("27_Find_Nth_Node_From_End.cpp", "Find Nth Node From End", "To be implemented.", "O(N)", "O(1)", "    ListNode* findNthFromEnd(ListNode* head, int n) {\n        // TODO\n        return nullptr;\n    }"),
        ("28_Remove_Nth_Node_From_End.cpp", "Remove Nth Node From End", "Maintain gap of n between fast and slow pointers.", "O(N)", "O(1)", "    ListNode* removeNthFromEnd(ListNode* head, int n) {\n        ListNode* dummy = new ListNode(0);\n        dummy->next = head;\n        ListNode* slow = dummy;\n        ListNode* fast = dummy;\n        for (int i = 0; i <= n; i++) {\n            fast = fast->next;\n        }\n        while (fast != nullptr) {\n            slow = slow->next;\n            fast = fast->next;\n        }\n        ListNode* temp = slow->next;\n        slow->next = slow->next->next;\n        delete temp;\n        ListNode* newHead = dummy->next;\n        delete dummy;\n        return newHead;\n    }"),
        ("29_Detect_Cycle.cpp", "Detect Cycle", "Floyd's Cycle Detection. If slow and fast pointers meet, cycle exists.", "O(N)", "O(1)", "    bool hasCycle(ListNode *head) {\n        ListNode* slow = head;\n        ListNode* fast = head;\n        while (fast != nullptr && fast->next != nullptr) {\n            slow = slow->next;\n            fast = fast->next->next;\n            if (slow == fast) return true;\n        }\n        return false;\n    }"),
        ("30_Find_Start_of_Cycle.cpp", "Find Start of Cycle", "To be implemented.", "O(N)", "O(1)", "    ListNode *detectCycle(ListNode *head) {\n        // TODO\n        return nullptr;\n    }"),
        ("31_Length_of_Cycle.cpp", "Length of Cycle", "To be implemented.", "O(N)", "O(1)", "    int cycleLength(ListNode* head) {\n        // TODO\n        return 0;\n    }")
    ],
    dirs[2][0]: [
        ("32_Merge_Two_Sorted_Lists.cpp", "Merge Two Sorted Lists", "Use a dummy node and compare values from both lists.", "O(N+M)", "O(1)", "    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {\n        ListNode* dummy = new ListNode(0);\n        ListNode* curr = dummy;\n        while (list1 != nullptr && list2 != nullptr) {\n            if (list1->val <= list2->val) {\n                curr->next = list1;\n                list1 = list1->next;\n            } else {\n                curr->next = list2;\n                list2 = list2->next;\n            }\n            curr = curr->next;\n        }\n        if (list1 != nullptr) curr->next = list1;\n        if (list2 != nullptr) curr->next = list2;\n        ListNode* head = dummy->next;\n        delete dummy;\n        return head;\n    }"),
        ("33_Intersection_of_Two_Lists.cpp", "Intersection of Two Lists", "To be implemented.", "O(N+M)", "O(1)", "    ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {\n        // TODO\n        return nullptr;\n    }"),
        ("34_Union_of_Two_Lists.cpp", "Union of Two Lists", "To be implemented.", "O(N+M)", "O(N)", "    ListNode* unionTwoLists(ListNode* head1, ListNode* head2) {\n        // TODO\n        return nullptr;\n    }"),
        ("35_Compare_Two_Lists.cpp", "Compare Two Lists", "To be implemented.", "O(N)", "O(1)", "    bool compareLists(ListNode* head1, ListNode* head2) {\n        // TODO\n        return false;\n    }"),
        ("36_Add_Two_Numbers.cpp", "Add Two Numbers", "To be implemented.", "O(max(N,M))", "O(1)", "    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {\n        // TODO\n        return nullptr;\n    }")
    ],
    dirs[3][0]: [
        ("37_Remove_Duplicates_Unsorted.cpp", "Remove Duplicates (Unsorted)", "To be implemented.", "O(N)", "O(N)", "    ListNode* removeDuplicates(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("38_First_Unique_Node.cpp", "First Unique Node", "To be implemented.", "O(N)", "O(N)", "    ListNode* firstUniqueNode(ListNode* head) {\n        // TODO\n        return nullptr;\n    }"),
        ("39_Copy_List_with_Random_Pointer.cpp", "Copy List with Random Pointer", "To be implemented.", "O(N)", "O(N)", "    // TODO\n")
    ],
    dirs[4][0]: [
        ("40_Recursive_Traversal.cpp", "Recursive Traversal", "To be implemented.", "O(N)", "O(N)", "    void recursiveTraversal(ListNode* head) {\n        // TODO\n    }"),
        ("41_Recursive_Reverse.cpp", "Recursive Reverse", "To be implemented.", "O(N)", "O(N)", "    ListNode* recursiveReverse(ListNode* head) {\n        // TODO\n        return nullptr;\n    }"),
        ("42_Recursive_Search.cpp", "Recursive Search", "To be implemented.", "O(N)", "O(N)", "    bool recursiveSearch(ListNode* head, int val) {\n        // TODO\n        return false;\n    }"),
        ("43_Recursive_Length.cpp", "Recursive Length", "To be implemented.", "O(N)", "O(N)", "    int recursiveLength(ListNode* head) {\n        // TODO\n        return 0;\n    }"),
        ("44_Recursive_Merge.cpp", "Recursive Merge", "To be implemented.", "O(N+M)", "O(N+M)", "    ListNode* recursiveMerge(ListNode* l1, ListNode* l2) {\n        // TODO\n        return nullptr;\n    }")
    ],
    dirs[5][0]: [
        ("45_Palindrome_Linked_List.cpp", "Palindrome Linked List", "Find middle, reverse second half, and compare.", "O(N)", "O(1)", "    bool isPalindrome(ListNode* head) {\n        if (!head || !head->next) return true;\n        ListNode* slow = head;\n        ListNode* fast = head;\n        while (fast->next && fast->next->next) {\n            slow = slow->next;\n            fast = fast->next->next;\n        }\n        ListNode* prev = nullptr;\n        ListNode* curr = slow->next;\n        while (curr) {\n            ListNode* nextNode = curr->next;\n            curr->next = prev;\n            prev = curr;\n            curr = nextNode;\n        }\n        ListNode* p1 = head;\n        ListNode* p2 = prev;\n        while (p2) {\n            if (p1->val != p2->val) return false;\n            p1 = p1->next;\n            p2 = p2->next;\n        }\n        return true;\n    }"),
        ("46_Reorder_List.cpp", "Reorder List", "To be implemented.", "O(N)", "O(1)", "    void reorderList(ListNode* head) {\n        // TODO\n    }"),
        ("47_Odd_Even_Linked_List.cpp", "Odd Even Linked List", "To be implemented.", "O(N)", "O(1)", "    ListNode* oddEvenList(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("48_Sort_Linked_List.cpp", "Sort Linked List", "To be implemented.", "O(N log N)", "O(log N)", "    ListNode* sortList(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("49_Partition_List_Around_X.cpp", "Partition List Around X", "To be implemented.", "O(N)", "O(1)", "    ListNode* partition(ListNode* head, int x) {\n        // TODO\n        return head;\n    }"),
        ("50_Flatten_Linked_List.cpp", "Flatten Linked List", "To be implemented.", "O(N)", "O(1)", "    // TODO\n")
    ],
    dirs[6][0]: [
        ("51_Reverse_Nodes_in_K_Group.cpp", "Reverse Nodes in K Group", "Check length, reverse k nodes, recursively or iteratively connect.", "O(N)", "O(1)", "    ListNode* reverseKGroup(ListNode* head, int k) {\n        ListNode* curr = head;\n        int count = 0;\n        while (curr != nullptr && count != k) { // find the k+1 node\n            curr = curr->next;\n            count++;\n        }\n        if (count == k) { // if k+1 node is found\n            curr = reverseKGroup(curr, k); // reverse list with k+1 node as head\n            while (count-- > 0) { // reverse current k-group\n                ListNode* tmp = head->next;\n                head->next = curr;\n                curr = head;\n                head = tmp;\n            }\n            head = curr;\n        }\n        return head;\n    }"),
        ("52_Rotate_Right_by_K.cpp", "Rotate Right by K", "To be implemented.", "O(N)", "O(1)", "    ListNode* rotateRight(ListNode* head, int k) {\n        // TODO\n        return head;\n    }"),
        ("53_Swap_Kth_From_Beginning_and_End.cpp", "Swap Kth Node", "To be implemented.", "O(N)", "O(1)", "    ListNode* swapNodes(ListNode* head, int k) {\n        // TODO\n        return head;\n    }"),
        ("54_Segregate_Even_and_Odd_Nodes.cpp", "Segregate Even and Odd", "To be implemented.", "O(N)", "O(1)", "    ListNode* segregateEvenOdd(ListNode* head) {\n        // TODO\n        return head;\n    }"),
        ("55_Clone_Complex_Linked_List.cpp", "Clone Complex List", "To be implemented.", "O(N)", "O(N)", "    // TODO\n"),
        ("56_LRU_Cache.cpp", "LRU Cache", "To be implemented.", "O(1)", "O(N)", "    // TODO\n"),
        ("57_LFU_Cache.cpp", "LFU Cache", "To be implemented.", "O(1)", "O(N)", "    // TODO\n"),
        ("58_Design_Browser_History.cpp", "Design Browser History", "To be implemented.", "O(1)", "O(N)", "    // TODO\n"),
        ("59_Design_Music_Playlist.cpp", "Design Music Playlist", "To be implemented.", "O(1)", "O(N)", "    // TODO\n"),
        ("60_Design_Text_Editor_Cursor.cpp", "Design Text Editor Cursor", "To be implemented.", "O(1)", "O(N)", "    // TODO\n")
    ]
}

for folder, _ in dirs:
    if folder in problems:
        for file_name, prob_name, approach, tc, sc, sol in problems[folder]:
            pattern_name = os.path.basename(folder)
            content = boilerplate.format(
                problem_name=prob_name,
                pattern_name=pattern_name,
                approach=approach,
                tc=tc,
                sc=sc,
                solution=sol
            )
            create_file(folder, file_name, content)

print("Remaining levels generated successfully!")
