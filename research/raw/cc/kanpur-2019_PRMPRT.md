B - Prime-partite Graph Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### B - Prime-partite Graph

We have a graph with NNN nodes (numbered 111 through NNN). For each valid uuu and vvv, there is an undirected edge between nodes uuu and vvv if vvv is a prime divisor of uuu or uuu is a prime divisor of vvv.

You should answer QQQ queries. In each query, you should find the length of the shortest path between two given nodes aaa and bbb or determine that there is no path between them.

**Note**: Because of large I/O, please use fast I/O methods.

### Input Format

* The first line of the input contains a single integer NNN.
* The second line contains a single integer QQQ.
* Each of the next QQQ lines contains two space-separated integers aaa and bbb describing a query.

### Output Format

For each query, print a single line containing one integer - the distance between the nodes or −1-1−1 if the nodes are not connected.

### Constraints

* 1≤N,Q≤1061 \le N, Q \le 10^61≤N,Q≤106
* 2≤a,b≤N2 \le a, b \le N2≤a,b≤N

### Sample 1:

Input

Output

```
20
3
2 3
2 6
2 9
```

```
2
1
3
```

### Explanation:

For a=2a = 2a=2 and b=9b = 9b=9, one possible shortest path is 2→6→3→92 \rightarrow 6 \rightarrow 3 \rightarrow 92→6→3→9.

---

More Info

Time limit1 secs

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

20
3
2 3
2 6
2 9

Visualize Code

RunSubmit