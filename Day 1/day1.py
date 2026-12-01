#-------------- Part One
""" perserved to show historical progress on solving the puzzle
#step one
list_of_id=[]
top_3_repeats=[]
def read_input():
    with open("input_day_one.txt") as f: 
        for numbers in f:
            list_of_id.append(numbers.strip())
    return list_of_id

#step two: mode detector
def find_3most_repeated(list_of_id):
    counts ={}
    for ids in list_of_id:
        counts[ids] =counts.get(ids,0)+1

    top_3_repeats = sorted(counts, key= counts.get, reverse=True)[:3]    
    return top_3_repeats

#step three: multiply to find the key:
def key_id(three_ids):
    result = 1
    for id in three_ids:
        result = result*int(id)
    return result    

read_input()
three_ids = find_3most_repeated(list_of_id)
print(key_id(three_ids))
"""
#step one: transforms the text file given to a list
list_of_id=[]
def read_input():
    with open("Day 1\input_day_one.txt") as f: 
        for numbers in f:
            list_of_id.append(numbers.strip())
    return list_of_id

#step two: mode detector
def find_3most_repeated(list_of_id):
    counts ={}
    for ids in list_of_id:
        counts[ids] =counts.get(ids,0)+1

    repeats = sorted(counts, key= counts.get, reverse=True)   #this now reflects all ids repeated
    return repeats

#step three: multiply to find the key:
def key_id(three_ids):
    result = 1
    for id in three_ids:
        result = result*int(id)
    return result    

read_input()
three_ids = find_3most_repeated(list_of_id)
#transform the entire list to the only parts we need for first half
three_ids_most=three_ids[:3] 
print(key_id(three_ids_most))
#now here we develop the solution for part two:
three_ids_least=three_ids[-3:]
print(key_id(three_ids_least))  
     