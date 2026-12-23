Usain Bolt vs Tiger Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:1010

Expand

[Prev](/problems/null)[Next](/problems/CUTSQRS)

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Usain Bolt vs Tiger

Back in 2015, Usain Bolt announced that he'll be retiring after the 2017 World Championship. Though his final season did not end gloriously, we all know that he is a true legend and we witnessed his peak during 2008 - 2013.

Post retirement, Usain Bolt is still leading an adventurous life. He's exploring the unexplored parts of the globe. But sometimes he gets bored, and reads questions asked about him on Quora. One such question he read was, "Who would win a race between Usain Bolt and a tiger if the race is on a straight line track and the tiger is distancetoBoltdistancetoBoltdistancetoBolt meters behind Bolt? The finishing point is finishfinishfinish meters away from Bolt's starting position. The tiger starts with an initial speed of 000 meter/secondmeter/secondmeter/second, and will accelerate itself with tigerAccelarationtigerAccelarationtigerAccelaration m/s2m/s^2m/s2. Bolt can run with a constant speed of boltSpeedboltSpeedboltSpeed m/sm/sm/s from start to finish. Given these values, find out who will win the race - Bolt or the tiger?"

Note that Bolt will win the race if and only if he touches the finishing line before the tiger touches it. If both of them finish together, the tiger is announced as the winner since Bolt was given an initial advantage. See the figure below for more clarity.

![Race Diagram](https://s3.amazonaws.com/codechef_shared/download/ICPCAM19/Capture.PNG)

Since Bolt was busy practicing in the tracks during his Physics school classes, he is asking for your help to solve the question. Can you please help him?

He just remembers two formulae from the class, and thinks that they will be useful to you:

* Displacement (SSS) = ut+12at2ut + \frac{1}{2}at^2ut+21​at2 where uuu is the initial velocity, aaa is the acceleration, and ttt is the time taken.
* Velocity = DisplacementTime\frac{Displacement}{Time}TimeDisplacement​

### Input Format

* The first line will contain TTT, the number of testcases. Then the description of each test case follow.
* Each test case contains 4 integers finishfinishfinish, distancetoBoltdistancetoBoltdistancetoBolt, tigerAccelarationtigerAccelarationtigerAccelaration, boltSpeedboltSpeedboltSpeed.

### Output Format

For each testcase, output in a single line, the word "Bolt" or "Tiger" without quotes, depending on whether Bolt wins or the tiger wins.

### Constraints

* 1≤T≤1000001 \leq T \leq 1000001≤T≤100000
* 1≤finish≤1051 \leq finish \leq 10^51≤finish≤105
* 1≤distancetoBolt≤1051 \leq distancetoBolt \leq 10^51≤distancetoBolt≤105
* 1≤tigerAccelaration≤1051 \leq tigerAccelaration \leq 10^51≤tigerAccelaration≤105
* 1≤boltSpeed≤1051 \leq boltSpeed \leq 10^51≤boltSpeed≤105

### Sample 1:

Input

Output

```
2
10 100 10 10
100 10 5 10
```

```
Bolt
Tiger
```

---

More Info

Time limit1 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[bipin2](https://www.codechef.com/users/bipin2)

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
10 100 10 10
100 10 5 10

Visualize Code

RunSubmit