## 🧩 Solution Breakdown Structure

### Day 2 — Fulminating Farmland

**Problem:** <br> 
#### Part One:
Given a travel path as roygbv calculate how much travel distance it costs according to the provided instructions
note that the value is calculated by how much should you move to the next instance of the same target you are provided.  
#### Part Two:
Using the same travel path, reorganize the instructions provided to find the set of instructions needed
to travel the farthest.

**Approach:**<br> 
My initial reaction was one of happiness since there was a mention of robotics, then I started to have the worst headache (but hey, at least I survived it xd).

**Part One:**<br> 

For Part One, I first realized that the path and the examples could be simplified into a fixed sequence: `roygbv`. This means that whenever I need to move to a waypoint that I have already crossed, the path simply starts again from the beginning. Hence why I considered it a circular path.<br> 

My plan consisted of two steps. First, read the instructions from the provided input file. For this, I reimplemented my method from yesterday, and this time, upon learning from my previous mistakes, I used the fact that I needed to process individual characters to my advantage.<br> 

**Step Two: Recording the odometry of our travel.**<br> 

Initially, I was thinking about approaches like sliding windows or two pointers. However, I later realized those wouldn't be necessary because we have a very specific set of rules to follow.<br> 

If the waypoint I need to reach is the same as my current position, the travel distance is six. Otherwise, I can subtract the starting position from the target position to calculate the distance between them. To prevent negative values when the target is behind my current position, I used modulo six. This allows the calculation to wrap around the circular path and return the correct forward distance.<br> 

For accumulating the total travel cost, I originally considered storing the progress of each waypoint in a list. However, I realized that I could simply add each calculated distance directly to the odometry variable, which I implemented as an integer.<br> 

Finally, I updated the current position to reflect that the target waypoint had now become our new starting point. This process repeats until all instructions have been processed.<br> 

**Part Two:**<br> 

The second part was the one that took me the most time to understand and for which I struggled to find the correct strategy.<br> 

One thing I noticed when reading the problem was that I needed a way to count how many times each waypoint appeared in the instructions. So I brought back the same frequency-counting method from yesterday. Essentially, the idea was to create a budget for each instruction, allowing me to keep track of how many occurrences of each waypoint were still available.<br> 

What really froze me or delayed me was figuring out how to determine which waypoint should be selected next.<br> 

My initial thought was to simply repeat the starting waypoint because it provides a travel distance of six, doing this as many times as possible until I ran out of repetitions, and then moving to the farthest available waypoint.<br> 

However, after reconsidering the problem and discussing different approaches, I started questioning whether repeating the current waypoint was necessarily the best decision. Instead, I explored a greedy approach where I would look for a different waypoint that:<br> 

- One: Is the farthest away from my current position.
- Two: Still has available occurrences in the instruction budget.
<br> 
Most importantly, I realized that these conditions needed to be evaluated every time I moved to a different waypoint. This meant that both the current position and the remaining instruction budget had to be updated throughout the reconstruction process.<br> 

For the implementation, I created a function to reconstruct the program using the original input length and a copy of the frequency budget to keep track of the remaining instructions. This function relies on two smaller helper functions: `get_best_next()`, which determines the next waypoint to select, and `whofarthest()`, which calculates which available waypoint is farthest from the current position.<br> 

The latter uses a similar modular arithmetic approach to the one I implemented in Part One, but instead of calculating the distance for the original instructions, it helps determine which available waypoint would provide the greatest immediate travel distance.<br> 


**Implementation:**

- Input processing: Text File -> List of waypoints
- Data structures: Lists and Dictionaries
- Algorithm: Frequency Counting + cyclic sequence reconstruction
- Key operations: Dictionary lookup, frequency increment, list extension, modular arithmetic

**Challenges & Learnings:**

The biggest challenge this time was definitely Part Two. Initially, I struggled to figure out how to reorganize the instructions to maximize the robot's total travel distance. My first instinct was to repeat the current waypoint as many times as possible since staying on the same waypoint gives us a travel value of six. However, I eventually started questioning whether that was actually the best strategy.<br>

I then explored using frequency counting to create a budget of available instructions and experimented with a greedy approach. My idea was to determine which waypoint was the farthest from my current position while also considering how many repetitions were left. I tried to build this logic using helper functions, but I needed some guidance to properly complete the implementation and understand how to approach the optimization.<br>

One thing I took away from this challenge was that having a reasonable idea doesn't necessarily mean that the implementation is correct or that the strategy is optimal. I still have some work to do when it comes to translating these optimization ideas into working algorithms, but that's part of the learning process.<br>

Overall, this one definitely gave me a headache compared to yesterday, but hey, at least it was robotics-related xd.

**Complexity Analysis:**

- Time Complexity: O(n)
- Space Complexity: O(n+k) <br>
where:<br>
n = total number of instructions.
k = number of unique waypoints.

**Results:**

| Part | Answer | Status |
|---|---|---|
| Part 1 | <details><summary>🔒 Answer </summary> 3341</details>| ⭐ |
| Part 2 | <details><summary>🔒 Answer </summary> 5497</details> | ⭐ |

**Key Takeaway:**

Moral of the Story: IDK my head hurts i think compared to yesterday this was a bit more challenging to me, also i dont really like this kind of problems, optimization in scenarios like this one is not my strongest suit. I prefer to tinker around and prototype but i am willing to dig, fail, get this headaches and hopefully this helps me understand better problems like this one. (also i'm sorry but i dont get why is it needed on like normal every day to day implementations, i tried to imagine further away from the problem and i came up with nothing... maybe i am just tired )

---

### 🎧  What I Listened to While Solving

<p align="center">
  <a href="https://open.spotify.com/playlist/72sEJEglA17Vwk2iu3cqSL?si=823e72cd32fe4d41">
    <img src="https://img.shields.io/badge/Listen%20on%20Spotify-1DB954?style=for-the-badge&logo=spotify&logoColor=white" alt="Spotify Playlist"/>
  </a>
</p>

