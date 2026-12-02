#Oscars Logic -- yeah no clean up so sorry for the mess i just like how this mess gave me the solution 
# Pre: Yepee a robotics related problem, 
# noticing that we can use the same function for the input maybe it will be a standard¿¿¿
# Plan:
# Step one: Read inputs from the file
# step two: now we need to know how much to move the robots path is repetitive like a circle
# hence we just need roygbv no need to expand more than this
# for this i think we can do something like sliding window
# or like two pointers¿¿¿ and the distance between them will be calculated to determine the value
# important our input is the program to tell us how we move
# Step Three: sum all the values by the move and return it

#globally no matter what [so far] the path is always like this: roygbv
travelpath = "roygbv"
 
#step one read inputs
def read_input():
    travel_waypoints_log = []
    with open("Day 2/input_day_two.txt") as f: 
        for numbers in f.read():
            travel_waypoints_log.append(numbers.strip())
    return travel_waypoints_log

#step two method to record the odometry of the robot
def travel(program):
    odometry_travel = 0 #our odometery to determine how far are we traveling,
    #iswitched to an int bcs we can kill two birds and cheapen if i use the travel path as a string 
    # rather than a list as i envisioned originally 
    start_position = 0 # we always start in this point when we boot    
    for instruction in program:
        target = travelpath.index(instruction) #uncomment if crash and replace un the string
        if (target!=start_position):
            distance = (target - start_position)%6 #get the distance, the mod is to just to clarify to prevent the subs 
            #give outlandish values ie target of 3 and we are on position five it will return  minus two
            odometry_travel = odometry_travel + distance # update the distance to reflect on odometry
        else:
            odometry_travel = odometry_travel + 6

        #no matter what always update to the end:
        start_position  = target        


    return odometry_travel

program = read_input()
print(travel(program))


#FOR PART TWO:
#Oscu¿s live reation bruh omg who programed this robot:skull:
# well we could use a hashmap to get the frequency first to determine how much is the repeats like in day one
# and after that it will be our wordbank to build the new sequence
# thinking it outloud there are two possibilities we can create an identical roygbv assuming we have the 
# same number for each and this case we can create a very good consistency and max, if not we can use a slide
# window to calculate the pair ups who ever has a large number wull be the next waypoint to go

#direct copy with modified to fit day puzzle solution:
def find_times_repeated(program):
    counts ={}
    for waypoints in program:
        counts[waypoints] =counts.get(waypoints,0)+1

    return counts #now we get the hashmap to see the budget 

#print(find_times_repeated(program)) # result was: {'v': 180, 'b': 222, 'y': 167, 'o': 191, 'r': 157}
#ok so we always start with the same start point that being r or zero so no problem there
#there for for optimization we know that the budget does contain rs so those have to be the first instruction


#the trick is that we need to always look from the position we are on the waypoint to determine who is the 
# farthest this will determine who do we choose, in the case where there are two of the same travel cost 
# the one with more surpluss will be used preserving those of lower to be consumed for later

#helper to check relative to current point who is farthest
def whofarthest(start_position,budget):
    farthest = 0
    who = None #asume that doing the repeat will be better to init
    for char in travelpath:
        if budget.get(char):
            distance = (travelpath.index(char) - travelpath.index(start_position))%6 #whats the real distance
            if distance == 0: #remmber that the distance difference as zero means it moved six times
                distance = 6
            if farthest < distance : #not only distance matters we need to see if the element also exists
                who = char
                farthest = distance
    return who

def get_best_next(current,budget):
    """# Find the available character with the greatest
    surpluss_repeat = budget.get(current) #check the budget first
    if surpluss_repeat > 0:
        #check who is the farthest
        diffwapoint=whofarthest(current,budget)
        if  diffwapoint!= current: #case one: someone else is farther -one to save the repeats for later
            #before moving: check if by any chance their surpluss can be tied or not
            surpluss_diffwapoint = budget.get(diffwapoint)
            if surpluss_repeat < surpluss_diffwapoint:   #case one a : the surpluss of the repeats is scarces
                budget[diffwapoint] -= 1#remove it form your budget since you consumed it 
                return diffwapoint
            else: #case one b: the surpluss of the diff is much lower so save it for later
                budget[current] -= 1 #remove it form your budget since you consumed it 
                return current
        elif diffwapoint == current: #case two the current is better 
            budget[current] -= 1 #remove it form your budget since you consumed it 
            return current
    else: 
        diffwapoint=whofarthest(current)
        budget[diffwapoint] -= 1#remove it form your budget since you consumed it 
        return diffwapoint    --perserved for historical progress"""
    next_waypoint = whofarthest(current, budget)

    if next_waypoint is not None:
        budget[next_waypoint] -= 1

    return next_waypoint


def reconstruct_program(program,budget): 
    new_program=[] #list to dump in the new set of instructions
    current = "r" #init the current on r since that is our start point
    for _ in program:
        next_waypoint= get_best_next(current,budget) #pass to function to determine who is the next one
        if next_waypoint is None:
            break
        new_program.append(next_waypoint) #program starts building the next waypoint
        current = next_waypoint #update the current move to that way point cycle repeats
    return new_program    

budget = find_times_repeated(program)
optimized_program = reconstruct_program(program, budget.copy())
print(travel(optimized_program))