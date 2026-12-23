J - Recursion Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### J - Recursion

Let nnn be a non-negative integer power of 222.  
We define a recurrence relation as follows:

fn(x)={1,if 1≤x≤n,(fn(x−1)+fn(x−n)) mod 2,if x>n.f\_n(x) =
\begin{cases}
1, & \text{if } 1 \le x \le n, \\
\bigl(f\_n(x-1) + f\_n(x-n)\bigr) \bmod 2, & \text{if } x > n.
\end{cases}fn​(x)={1,(fn​(x−1)+fn​(x−n))mod2,​if 1≤x≤n,if x>n.​

Given nnn and mmm, find fn(m)f\_n(m)fn​(m).

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of a single line of input, containing two space-separated integers nnn and mmm.

### Output Format

For each test case, output a single integer: the value of fn(m)f\_n(m)fn​(m).

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 1≤n,m≤10181 \leq n, m \leq 10^{18}1≤n,m≤1018
* nnn is a non-negative integral power of 222.

### Sample 1:

Input

Output

```
6
1 1
1 2
2 3
2 4
288230376151711744 685646715905549873
68719476736 803900416566661387
```

```
1
0
0
1
1
0
```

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

6
1 1
1 2
2 3
2 4
288230376151711744 685646715905549873
68719476736 803900416566661387

Visualize Code

RunSubmit