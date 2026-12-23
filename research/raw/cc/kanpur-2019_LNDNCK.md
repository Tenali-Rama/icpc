Nicks Landing Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Nicks Landing

In a city called *Nick's Landing*, there are NNN people (numbered 111 through NNN). For each valid iii, the iii-th person has beauty BiB\_iBi​ and politeness PiP\_iPi​; no two people are equally beautiful.

You should answer QQQ queries. In each query, you are given two integers LLL and RRR, and you should calculate Score(L,R)Score(L, R)Score(L,R) as defined below:

```
Score (L, R) :
    Initialize empty Lists Q, OddQ, EvenQ
    For each person with id between [L, R] : 
        add his id to List Q
    Sort Q in increasing order of the beauty value of the persons
    Flag = 0;
    For each person's id in Q : 
        Flag = 1 - Flag
        If (Flag == 1) append his id to List OddQ
        Else append his id to List EvenQ  
    Return DiffSum (OddQ) + DiffSum (EvenQ)

DiffSum (Z[1...n]) :
    Sum = 0
    For i = 2 to n :
        u = Z[i]
        v = Z[i - 1]
        Sum = Sum + |P[u] - P[v]|
    Return Sum
```

### Input Format

* The first line of the input contains a single integer NNN.
* Each of the next NNN lines contains two space-separated integers BiB\_iBi​ and PiP\_iPi​.
* The next line contains a single integer QQQ.
* Each of the next QQQ lines contains two space-separated integers LLL and RRR describing a query.

### Output Format

For each query, print a single integer (answer to the query) in a single line.

### Constraints

* 1≤N,Q≤2⋅1051 \le N, Q \le 2 \cdot 10^51≤N,Q≤2⋅105
* 1≤Bi,Pi≤2⋅1051 \le B\_i, P\_i \le 2 \cdot 10^51≤Bi​,Pi​≤2⋅105
* 1≤L≤R≤N1 \le L \le R \le N1≤L≤R≤N
* All beauty values are **distinct**.

### Sample 1:

Input

Output

```
6
2 1
4 6
1 4
3 10
6 4
5 8
5
1 3
1 6
3 6
2 5
4 4
```

```
2
15
10
8
0
```

### Explanation:

For the 222-nd query, Q={1,2,3,4,5,6}Q= \{1, 2, 3, 4, 5, 6\}Q={1,2,3,4,5,6}.

If we sort them according to the persons's beauty value, then Q={3,1,4,2,6,5}.Q =\{3, 1, 4, 2, 6, 5\}.Q={3,1,4,2,6,5}.

Now, OddQ={3,4,6}OddQ = \{3, 4, 6\}OddQ={3,4,6} and EvenQ={1,2,5}EvenQ = \{1, 2, 5\}EvenQ={1,2,5}

So, DiffSumDiffSumDiffSum (OddQ)=(OddQ) = (OddQ)= |P3P\_3P3​ - P4P\_4P4​| +++ |P4P\_4P4​ - P6P\_6P6​| === 6+26 + 26+2 === 8.8.8.

Similarly, DiffSumDiffSumDiffSum (EvenQ)=(EvenQ) =(EvenQ)= |P1P\_1P1​ - P2P\_2P2​| +++ |P2P\_2P2​ - P5P\_5P5​| === 5+25 + 25+2 === 7.7.7.

So Score=7+8=15.Score = 7 + 8 = 15.Score=7+8=15.

---

More Info

Time limit6 secs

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

6
2 1
4 6
1 4
3 10
6 4
5 8
5
1 3
1 6
3 6
2 5
4 4

Visualize Code

RunSubmit