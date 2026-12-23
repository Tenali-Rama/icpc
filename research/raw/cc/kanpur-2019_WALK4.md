Walk 4 steps Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Walk 4 steps

You are given a weighted undirected graph consisting of nnn nodes and mmm edges. The nodes are numbered from 111 to nnn. The graph does not contain any multiple edges or self loops.

A walk WWW on the graph is a sequence of vertices (with repetitions of vertices and edges allowed) such that every adjacent pair of vertices in the sequence is an edge of the graph. We define the cost of a walk WWW, Cost(W)Cost(W)Cost(W), as the maximum over the weights of the edges along the walk.

You will be given qqq queries. In each query, you will be given an integer XXX.  
You have to count the number of different walks WWW of length 444 such that Cost(W)=XCost(W) = XCost(W)=X.  
Two walks are considered different if they do not represent the same edge sequence.

### Input Format

* First line contains 2 integers: the number of nodes nnn and number of edges mmm.
* Next mmm lines each describe uuu, vvv, and www, describing an edge between uuu and vvv with weight www.
* Next line contains qqq, the number of queries.
* Next qqq lines each describe an integer XXX - the cost of the walk in the query.

### Output Format

For each query, output in a single line the number of different possible walks.

### Constraints

* 1≤n≤1001 \leq n \leq 1001≤n≤100
* 1≤m≤n(n−1)21 \leq m \leq \frac{n (n-1)}{2}1≤m≤2n(n−1)​
* 1≤u,v≤n1 \leq u, v \leq n1≤u,v≤n
* 1≤w≤1001 \leq w \leq 1001≤w≤100
* 1≤q≤1001 \leq q \leq 1001≤q≤100
* 1≤X≤1001 \leq X \leq 1001≤X≤100

### Sample 1:

Input

Output

```
3 3
1 2 1
2 3 2
3 1 3
3
1
2
3
```

```
2
10
36
```

### Explanation:

For X=2X = 2X=2, all possible 101010 walks are listed below:

* 1 -> 2 -> 1 -> 2 -> 3
* 1 -> 2 -> 3 -> 2 -> 1
* 1 -> 2 -> 3 -> 2 -> 3
* 2 -> 1 -> 2 -> 3 -> 2
* 2 -> 3 -> 2 -> 1 -> 2
* 2 -> 3 -> 2 -> 3 -> 2
* 3 -> 2 -> 1 -> 2 -> 1
* 3 -> 2 -> 1 -> 2 -> 3
* 3 -> 2 -> 3 -> 2 -> 1
* 3 -> 2 -> 3 -> 2 -> 3

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[msi\_cse\_buet](https://www.codechef.com/users/msi_cse_buet)

C++

​

1

2

3

4

5

6

7

8

#include <bits/stdc++.h>

using namespace std;

int main() {

// your code goes here

}

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

3 3
1 2 1
2 3 2
3 1 3
3
1
2
3

Visualize Code

RunSubmit