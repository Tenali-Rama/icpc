Minimize the Distance Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Minimize the Distance

You are given two line segments AB\mathsf{AB}AB and CD\mathsf{CD}CD in NNN-dimensional space. Find the minimum distance between them, i.e. the minimum distance ∣PQ∣\mathsf{|PQ|}∣PQ∣ over all points P∈AB\mathsf{P} \in \mathsf{AB}P∈AB and Q∈CD\mathsf{Q} \in \mathsf{CD}Q∈CD.

**Note**: Because of large I/O, please use fast I/O methods.

### Input Format

* The first line of the input contains a single integer TTT denoting the number of test cases. The description of TTT test cases follows.
* The first line of each test case contains a single integer NNN.
* The second line contains NNN space-separated integers a1,a2,…,aNa\_1, a\_2, \ldots, a\_Na1​,a2​,…,aN​ denoting the coordinates of the point A\mathsf{A}A.
* The third line contains NNN space-separated integers b1,b2,…,bNb\_1, b\_2, \ldots, b\_Nb1​,b2​,…,bN​ denoting the coordinates of the point B\mathsf{B}B.
* The fourth line contains NNN space-separated integers c1,c2,…,cNc\_1, c\_2, \ldots, c\_Nc1​,c2​,…,cN​ denoting the coordinates of the point C\mathsf{C}C.
* The fifth line contains NNN space-separated integers d1,d2,…,dNd\_1, d\_2, \ldots, d\_Nd1​,d2​,…,dN​ denoting the coordinates of the point D\mathsf{D}D.

### Output Format

For each query, print a single line containing one real number - the minimum distance between the line segments. Your output will be considered correct if the absolute or relative error does not exceed 10−1210^{-12}10−12.

### Constraints

* 1≤T≤1051 \le T \le 10^51≤T≤105
* 3≤N≤1053 \le N \le 10^53≤N≤105
* 0≤ai,bi,ci,di≤1,0000 \le a\_i, b\_i, c\_i, d\_i \le 1,0000≤ai​,bi​,ci​,di​≤1,000 for each valid iii
* The sum of NNN over all test cases does not exceed 10610^6106

### Sample 1:

Input

Output

```
2
3
879 130 645
214 801 973
487 518 681
186 74 684
3
810 702 731
598 325 737
158 871 316
336 999 983
```

```
146.899739355990
587.980716360221
```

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

2
3
879 130 645
214 801 973
487 518 681
186 74 684
3
810 702 731
598 325 737
158 871 316
336 999 983

Visualize Code

RunSubmit