Convolution Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Convolution

You are given two integer sequences A1,A2,…,ANA\_1, A\_2, \ldots, A\_NA1​,A2​,…,AN​ and B1,B2,…,BMB\_1, B\_2, \ldots, B\_MB1​,B2​,…,BM​. For any two sequences U1,U2,…,UpU\_1, U\_2, \ldots, U\_pU1​,U2​,…,Up​ and V1,V2,…,VqV\_1, V\_2, \ldots, V\_qV1​,V2​,…,Vq​, we define
Score(U,V)=∑i=1p∑j=1qUi⋅Vj .Score(U, V) = \sum\_{i=1}^p \sum\_{j=1}^q U\_i \cdot V\_j \,.Score(U,V)=∑i=1p​∑j=1q​Ui​⋅Vj​.

You should process QQQ queries of three types:

* 111 LLL RRR XXX: Add XXX to each of the elements AL,AL+1,…,ARA\_L, A\_{L+1}, \ldots, A\_RAL​,AL+1​,…,AR​.
* 222 LLL RRR XXX: Add XXX to each of the elements BL,BL+1,…,BRB\_L, B\_{L+1}, \ldots, B\_RBL​,BL+1​,…,BR​.
* 333: Print Score(A,B)Score(A, B)Score(A,B) modulo 998,244,353998,244,353998,244,353.

### Input Format

* The first line of the input contains a single integer TTT denoting the number of test cases. The description of TTT test cases follows.
* The first line of each test case contains two integers, NNN and MMM, denoting the length of AAA and BBB respectively.
* The second line contains NNN integers, elements of AAA.
* The third line contains MMM integers, elements of BBB.
* The next line will contain an integer, QQQ, number of queries.
* Each of the next QQQ lines will contain one of 333 kinds of updates as mentioned in the statement.

It’s guaranteed that each update is a valid update operation.

### Output Format

For each query of the third type, print a single line containing one integer - the answer to that query.

### Constraints

* 1≤T≤101 \le T \le 101≤T≤10
* 2≤N,M,Q≤1052 \le N, M, Q \le 10^52≤N,M,Q≤105
* 0≤∣Ai∣,∣Bi∣,∣X∣≤1050 \le |A\_i|, |B\_i|, |X| \le 10^50≤∣Ai​∣,∣Bi​∣,∣X∣≤105

### Sample 1:

Input

Output

```
1
3 4
2 -1 5
3 3 2 4
6
3
1 2 3 -2
3
1 1 3 1
2 2 4 2
3
```

```
72
24
90
```

### Explanation:

Before the first operation, A=[2,−1,5], B=[3,3,2,4]A = [2, -1, 5],\ B = [3, 3, 2, 4]A=[2,−1,5], B=[3,3,2,4]

So, for the first operation,
Score(A, B)=2∗3+2∗3+2∗2+2∗4Score(A,\ B) = 2\*3 + 2\*3 + 2\*2 + 2\*4Score(A, B)=2∗3+2∗3+2∗2+2∗4 +(−1)∗3+ (-1)\*3+(−1)∗3 +(−1)∗3+ (-1)\*3+(−1)∗3 +(−1)∗2+ (-1)\*2+(−1)∗2 +++ (−1)∗4(-1)\*4(−1)∗4 +5∗3+ 5\*3+5∗3 +5∗3+ 5\*3+5∗3 +5∗2+ 5\*2+5∗2 +5∗4+ 5\*4+5∗4 =72.= 72.=72.

After the second query A=[2,−3,3]A = [2, -3, 3]A=[2,−3,3], B=[3,3,2,4]B = [3, 3, 2, 4]B=[3,3,2,4]

So, for the third query, Score(A,B)=2∗3+2∗3+2∗2Score(A, B) = 2\*3 + 2\*3 + 2\*2Score(A,B)=2∗3+2∗3+2∗2 +2∗4+ 2\*4+2∗4 +(−3)∗3+ (-3)\*3+(−3)∗3 +(−3)∗3+ (-3)\*3+(−3)∗3 +(−3)∗2+ (-3)\*2+(−3)∗2 +(−3)∗4+ (-3)\*4+(−3)∗4 +3∗3+ 3\*3+3∗3 +3∗3+ 3\*3+3∗3 +3∗2+ 3\*2+3∗2 +3∗4+ 3\*4+3∗4 =24= 24=24.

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

1
3 4
2 -1 5
3 3 2 4
6
3
1 2 3 -2
3
1 1 3 1
2 2 4 2
3

Visualize Code

RunSubmit