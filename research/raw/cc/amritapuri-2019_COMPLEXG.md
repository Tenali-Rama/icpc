A Complex Graph Problem Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### A Complex Graph Problem

A **weighted directed graph** consists of a set VVV of **vertices** and a collection EEE of **edges**. Each edge e∈Ee \in Ee∈E is an ordered triple e=(x,y,w)e = (x, y, w)e=(x,y,w) where x∈Vx \in Vx∈V and y∈Vy \in Vy∈V are vertices, called the **start** and **end** vertices of eee, respectively, and www is a number called the **weight** of eee.

A **walk** from vertex sss to vertex ttt is an *alternating* sequence of vertices and edges (v1,e1,v2,e2,…,ek−1,vk)(v\_1, e\_1, v\_2, e\_2, \ldots, e\_{k-1}, v\_k)(v1​,e1​,v2​,e2​,…,ek−1​,vk​) (there are kkk vertices and k−1k - 1k−1 edges in this sequence) satisfying the following:

* k≥1k \ge 1k≥1;
* v1=sv\_1 = sv1​=s;
* vk=tv\_k = tvk​=t;
* The start vertex of eie\_iei​ is viv\_ivi​ (for each iii from 111 to k−1k - 1k−1);
* The end vertex of eie\_iei​ is vi+1v\_{i+1}vi+1​ (for each iii from 111 to k−1k - 1k−1).

You are given a special weighted directed graph (V,E)(V, E)(V,E). The weights of the edges in this graph are **complex numbers**, that is, numbers of the form a+bia + bia+bi. Each complex weight a+bia + bia+bi satisfies the following:

* aaa and bbb are integers;
* a2+b2<5a^2 + b^2 < 5a2+b2<5.

We say that a walk from sss to ttt is **real** if the **product** of the weights of the edges in it is a real number. We call this product the **cost** of the walk.

Given two vertices sss and ttt, is there a **real** walk from sss to ttt? If so, what is the minimum possible cost of any real walk from sss to ttt? Note that:

* It may be possible for the costs of the real walks to be arbitrarily small; you must also detect if this is the case.
* If aaa and bbb are integers for every edge weight a+bia + bia+bi, then it can be shown that the cost of any real walk is an integer. In particular, the minimum possible cost is an integer.
* The minimum possible cost may be very large, so only output it modulo 998244353998244353998244353.

The product of two complex numbers a+bia + bia+bi and a′+b′ia' + b'ia′+b′i is defined by multiplying them via the distributive property and then reducing i2=−1i^2 = -1i2=−1. For example:

(3+4i)⋅(4−7i)=3⋅4−3⋅7i+4i⋅4−4i⋅7i=12−21i+16i−28i2=12−21i+16i−28(−1)=40−5i.\begin{align\*}
(3 + 4i)\cdot (4 - 7i)
&= 3\cdot 4 - 3\cdot 7i + 4i\cdot 4 - 4i\cdot 7i \\
&= 12 - 21i + 16i - 28i^2 \\
&= 12 - 21i + 16i - 28(-1) \\
&= 40 - 5i.
\end{align\*}(3+4i)⋅(4−7i)​=3⋅4−3⋅7i+4i⋅4−4i⋅7i=12−21i+16i−28i2=12−21i+16i−28(−1)=40−5i.​

We say that a complex number a+bia + bia+bi is *real* if b=0b = 0b=0. In this case, we consider a+bia + bia+bi equal to the real number aaa.

For real numbers m>0m > 0m>0 and aaa, we define (a mod m)(a \bmod m)(amodm) as the unique real number a′a'a′ such that 0≤a′<m0 \le a' < m0≤a′<m and a−a′a - a'a−a′ is divisible by mmm.

### Input Format

The first line contains TTT, the number of test cases. The following lines describe the test cases.

The first line of each test case contains two space-separated integers ∣V∣|V|∣V∣ and ∣E∣|E|∣E∣, where ∣V∣|V|∣V∣ denotes the number of vertices in VVV and ∣E∣|E|∣E∣ denotes the number of edges in EEE. For simplicity, the vertices are numbered 111 to ∣V∣|V|∣V∣.

The second line contains two space-separated integers sss and ttt representing two vertices (which may be equal).

The next ∣E∣|E|∣E∣ lines describe the edges. Each of the next ∣E∣|E|∣E∣ lines contains four space-separated integers xxx, yyy, aaa and bbb denoting that (x,y,a+bi)(x, y, a + bi)(x,y,a+bi) is an edge.

### Output Format

For each test case, output a single line containing:

* An integer denoting the minimum possible cost of any real walk from sss to ttt. (This number must be reduced modulo 998244353998244353998244353.)
* The string `NEGATIVE INFINITY` if the costs of the real walks are arbitrarily small.
* The string `NEGATIVE` if there is no real walk from sss to ttt.

### Constraints

* 1≤T≤1041 \leq T \leq 10^41≤T≤104
* 1≤∣V∣≤1051 \le |V| \le 10^51≤∣V∣≤105
* 0≤∣E∣≤1050 \le |E| \le 10^50≤∣E∣≤105
* The sum of the ∣V∣|V|∣V∣ in a single file is ≤3⋅105\le 3\cdot 10^5≤3⋅105
* The sum of the ∣E∣|E|∣E∣ in a single file is ≤3⋅105\le 3\cdot 10^5≤3⋅105
* 1≤s,t,x,y≤∣V∣1 \le s, t, x, y \le |V|1≤s,t,x,y≤∣V∣
* a2+b2<5a^2 + b^2 \lt 5a2+b2<5
* There may be edges with equal start and end vertices.
* There may be multiple edges between the same pair of vertices.

### Sample 1:

Input

Output

```
4
2 2
2 1
1 2 1 0
2 1 2 0
5 5
1 2
1 3 1 1
3 4 1 0
4 5 0 1
5 3 -1 0
3 2 1 1
2 2
1 2
1 2 -2 0
2 1 0 -2
4 6
1 3
1 2 -1 1
1 3 1 -1
1 4 1 1
2 2 -1 0
2 3 0 -1
3 4 1 1
```

```
2
998244351
NEGATIVE INFINITY
NEGATIVE
```

### Explanation:

In the second test case, the answer is −2-2−2, and −2-2−2 reduced modulo 998244353998244353998244353 is 998244351998244351998244351.

---

More Info

Time limit4 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[kevinsogo](https://www.codechef.com/users/kevinsogo)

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

4
2 2
2 1
1 2 1 0
2 1 2 0
5 5
1 2
1 3 1 1
3 4 1 0
4 5 0 1
5 3 -1 0
3 2 1 1
2 2
1 2
1 2 -2 0
2 1 0 -2
4 6
1 3
1 2 -1 1
1 3 1 -1
1 4 1 1
2 2 -1 0
2 3 0 -1
3 4 1 1

Visualize Code

RunSubmit