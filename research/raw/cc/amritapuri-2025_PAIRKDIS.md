E - Preventative Measures Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### E - Preventative Measures

*As part of the Smart Cities Mission, engineers are designing a highly efficient municipal utility grid. The network is currently structured as a tree with 2n2n2n connection hubs. To maintain load balance, a specialist named Bob is tasked with pairing these hubs into nnn distinct links such that the total length of all connections equals exactly kkk kilometers. However, to ensure the grid is resilient against specific synchronization failures, a lead architect named Alice must modify the network layout. She is authorized to decommission one existing transmission line and replace it with a new one, ensuring the network remains a single connected tree. Her objective is to reconfigure the grid so that it becomes mathematically impossible for Bob to achieve a total connection length of exactly kkk, thereby forcing a more robust distribution of the network load.*

---

Alice and Bob have a tree TTT consisting of 2n2n2n nodes numbered from 111 to 2n2n2n.

Bob has an integer kkk, and wants to find nnn pairs (x1,y1),(x2,y2),…,(xn,yn)(x\_1, y\_1), (x\_2, y\_2), \ldots, (x\_n, y\_n)(x1​,y1​),(x2​,y2​),…,(xn​,yn​) such that each integer from 111 to 2n2n2n appears in exactly one pair and the sum of distances ∑i=1ndist(xi,yi)=k\sum\_{i=1}^{n} \text{dist}(x\_i, y\_i) = k∑i=1n​dist(xi​,yi​)=k, where dist(xi,yi)\text{dist}(x\_i, y\_i)dist(xi​,yi​) denotes the distance between nodes xix\_ixi​ and yiy\_iyi​ in the tree, i.e. the number of edges on the (unique) path between xix\_ixi​ and yiy\_iyi​.

Alice doesn't want Bob to succeed. She can perform the following operation:

* Remove an edge (u,v)(u, v)(u,v) from TTT.
* Add a new edge (a,b)(a, b)(a,b) such that TTT remains a tree.

Note that it is allowed to choose the same edge to both delete and insert, which will just result in the original tree.

Help Alice find an edge (u,v)(u, v)(u,v) that should be deleted and an edge (a,b)(a, b)(a,b) that should be added.  
If there are multiple solutions, you may find any of them.

It can be proven that under the constraints of this problem, it is always possible to delete an edge and add an edge such that there do not exist nnn pairs (x1,y1),(x2,y2),…,(xn,yn)(x\_1, y\_1), (x\_2, y\_2), \ldots, (x\_n, y\_n)(x1​,y1​),(x2​,y2​),…,(xn​,yn​) where each integer from 111 to 2n2n2n appears in exactly one pair and the sum of distances equals kkk.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains two space-separated integers nnn and kkk.
  + The next 2n−12n-12n−1 lines describe the edges. The iii-th of these 2n−12n-12n−1 lines contains two space-separated integers uiu\_iui​ and viv\_ivi​, denoting an edge between uiu\_iui​ and viv\_ivi​ in the tree.

### Output Format

For each test case, output two lines:

* The first line should contain two integers uuu and vvv — meaning that edge (u,v)(u, v)(u,v) is to be deleted.
* The second line should contain two integers aaa and bbb — meaning that edge (a,b)(a, b)(a,b) is to be added.

If there are multiple solutions, print any of them.

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 2≤n≤2⋅1052 \leq n \leq 2\cdot 10^52≤n≤2⋅105
* 1≤k≤10121 \le k \le 10^{12}1≤k≤1012
* The input edges describe a tree on the vertex set {1,2,…,2n}\{1, 2, \ldots, 2n\}{1,2,…,2n}.
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
2
2 20
1 2
2 3
3 4
2 4
1 2
2 3
3 4
```

```
1 2
1 2
1 2
1 3
```

### Explanation:

**Test case 111:** The initial tree already has no way for Bob to obtain a score of k=20k = 20k=20, so Alice can simply remove and insert any existing edge.

**Test case 222:** The initial tree has a way for Bob to obtain a score of k=4k = 4k=4, for example by choosing pairs (1,4)(1, 4)(1,4) and (2,3)(2, 3)(2,3).  
Alice deletes edge (1,2)(1, 2)(1,2) and inserts (1,3)(1, 3)(1,3). In this new tree, Bob cannot obtain a score of 444.

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[nishank\_adm](https://www.codechef.com/users/nishank_adm)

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

2
2 20
1 2
2 3
3 4
2 4
1 2
2 3
3 4

Visualize Code

RunSubmit