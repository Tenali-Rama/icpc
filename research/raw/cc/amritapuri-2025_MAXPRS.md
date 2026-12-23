C - Path Pair Maximization Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### C - Path Pair Maximization

*As part of the Gati Shakti master plan, the Ministry of Railways is modernizing a regional cargo distribution network. The network is modeled as a tree with n logistics hubs, where each edge represents an indigenous freight corridor. To enhance the monitoring of high-value "Make in India" exports, the government has decided to upgrade exactly two of these corridors with advanced IoT-enabled tracking sensors. These two upgraded corridors will be designated as "Black" routes, while the remaining corridors remain standard "White" routes. A pair of hubs (u,v)(u,v)(u,v) is considered "security-monitored" if the unique freight path between them passes through at least one tracking-enabled Black corridor. To justify the investment in this new technology, the planners want to strategically choose which two corridors to upgrade so that the total number of security-monitored hub pairs is as high as possible. Your goal is to find this maximum number of monitored pairs for a given network layout.*

---

You are given a tree with nnn vertices numbered from 111 to nnn.

You must color **exactly two edges** of the tree black, and the rest of the edges will be colored white.

Find the **maximum** possible number of pairs of vertices (u,v)(u, v)(u,v) such that 1≤u<v≤n1 \le u < v \le n1≤u<v≤n and the shortest path from uuu to vvv contains at least one black edge.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains a single integer nnn — the number of vertices in the tree.
  + The next n−1n-1n−1 lines describe the edges. The iii-th of these n−1n-1n−1 lines contains two space-separated integers uiu\_iui​ and viv\_ivi​, denoting an edge between uiu\_iui​ and viv\_ivi​ in the tree.

### Output Format

For each test case, output a single integer — the maximum possible number of pairs of vertices (u,v)(u, v)(u,v) such that 1≤u<v≤n1 \le u < v \le n1≤u<v≤n and the shortest path from uuu to vvv contains at least one black edge.

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 3≤n≤2⋅1053 \leq n \leq 2\cdot 10^53≤n≤2⋅105
* 1≤ui,vi≤n1 \leq u\_i, v\_i \leq n1≤ui​,vi​≤n
* The input edges describe a tree on the vertex set {1,2,…,n}\{1, 2, \ldots, n\}{1,2,…,n}.
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
2
3
1 2
2 3
4
1 2
2 3
2 4
```

```
3
5
```

### Explanation:

**Test case 111:** There are only two edges, so we must color both black.  
Every pair of vertices will now have a black edge on the path between them, so the answer is 333.

**Test case 222:** One solution is to color the edges (1,2)(1, 2)(1,2) and (2,4)(2, 4)(2,4) black.  
Then, every path except the one from 222 to 333 will have a black edge on it, making the answer 6−1=56-1=56−1=5.

---

More Info

Time limit4 secs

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
3
1 2
2 3
4
1 2
2 3
2 4

Visualize Code

RunSubmit