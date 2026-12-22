#include <math.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>

typedef struct TournamentTree {
    int key; // key
    struct TournamentTree* right; // pointer to the right child
    struct TournamentTree* left; // pointer to the left child
    int depth; // node depth
} tTree;

tTree* Create(int count, int* array); // builds the tree
tTree* InitNode(int depth); // creates a node with key -2147483648 (int -inf)
void InitDFS(tTree* node, int tree_depth, int* array, int* i, int count); // walks depth-first and fills the leaves from the array
int Ceil(int n); // returns the rounded-up tree depth
void DeleteRoundWinner(tTree* node, tTree* parent); // picks the new winner, removing the previous one from the tree
double period(); // used to time the algorithm
void PrintLeaves(tTree* root); // prints the tree leaves