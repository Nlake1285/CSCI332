#------------------------------------------
# grasslearn.py
# By: Zenith Lake
# Date Started: 11/13/25
# Date Due: 11/17/25
# Course: CSCI 332 - Advanced Data Structures and Algorithms
#------------------------------------------

# Desription/TODO:
# Implement the max points on grass learn dynamic programming algorithm you
#  developed in the PL part of this assignment in the programming language of your choice.
#  For full credit, you should:
#  • Provide your source code.
#  • Run your program on at least two different inputs and show the output of your
#  program on those inputs.
#  • Have your program print the full dynamic programming table it builds.
#  • Have your program print the optimal solution it finds.

# Problem Statement:
# For your algorithms class, you have to use an online learning platrom called GrassLearn to complete your homework.
# Your homework consists of n questions, and you have to complete them in order (i.e. you cannot skip a question and go back to it later).
# Let TimeNeeded[1...n] be an array of positive integers where TimeNeeded[i] is the numebr of minutes required to answer Question i correctly.
# You can assume that you don't spend any time on questions that you answer incorrectly.
# Let Points[1...n] be an array of positive integers where Points[i] is the number of points Question i is worth.
# In order to get a grade that you're happy with, you want to earn at least p total points on this assignment.
# What is the minimum amount of minutes you need to spend in order to achieve this goal?

def algo(time_needed, points, target_points):
    """
    Solve the GrassLearn problem using dynamic programming.
    
    Args:
        time_needed: List of time needed for each question
        points: List of points for each question
        target_points: Minimum points needed
    
    Returns:
        Minimum time needed to achieve target_points
    """
    n = len(time_needed)
    
    # MinMinutes[i][j] = minimum time to get at least i points from questions j to n-1
    # We'll use a 2D table where:
    # - i ranges from 0 to target_points
    # - j ranges from 0 to n (n represents "no more questions")
    
    # Initialize MinMinutes table with infinity
    INF = float('inf')
    MinMinutes = [[INF for _ in range(n + 1)] for _ in range(target_points + 1)]
    
    # Base cases:
    # If we need 0 or fewer points, we need 0 time
    for j in range(n + 1):
        MinMinutes[0][j] = 0
    
    # If there are no more questions and we still need points, it's impossible
    for i in range(1, target_points + 1):
        MinMinutes[i][n] = INF
    
    # Fill the MinMinutes table from right to left, bottom to top
    for j in range(n - 1, -1, -1):  # From question n-1 to 0
        for i in range(target_points + 1):  # From 0 points needed to target_points
            # Option 1: Skip question j
            skip = MinMinutes[i][j + 1]
            
            # Option 2: Take question j
            take = INF
            if MinMinutes[max(0, i - points[j])][j + 1] != INF:
                take = MinMinutes[max(0, i - points[j])][j + 1] + time_needed[j]
            
            MinMinutes[i][j] = min(skip, take)
    
    return MinMinutes, MinMinutes[target_points][0]


def print_MinMinutes_table(MinMinutes, target_points, n):
    """Print the MinMinutes table in a readable format."""
    print("\nDynamic Programming Table:")
    print("MinMinutes[i][j] = minimum time to get at least i points from questions j to n-1")
    print()
    
    # Print header
    print("Points\\Questions", end="")
    for j in range(n + 1):
        if j == n:
            print(f"\t{j}(end)", end="")
        else:
            print(f"\tQ{j}", end="")
    print()
    
    # Print rows
    for i in range(target_points + 1):
        print(f"{i:8d}\t", end="")
        for j in range(n + 1):
            if MinMinutes[i][j] == float('inf'):
                print("∞\t", end="")
            else:
                print(f"{MinMinutes[i][j]}\t", end="")
        print()


def find_optimal_solution(MinMinutes, time_needed, points, target_points):
    """Find which questions to take for the optimal solution."""
    n = len(time_needed)
    solution = []
    i, j = target_points, 0
    
    while j < n and i > 0:
        # Check if we took question j or skipped it
        skip_cost = MinMinutes[i][j + 1]
        take_cost = float('inf')
        if MinMinutes[max(0, i - points[j])][j + 1] != float('inf'):
            take_cost = MinMinutes[max(0, i - points[j])][j + 1] + time_needed[j]
        
        if MinMinutes[i][j] == take_cost and take_cost < skip_cost:
            # We took question j
            solution.append(j)
            i = max(0, i - points[j])
        # else we skipped question j
        
        j += 1
    
    return solution


def test_examples():
    """Test the algorithm with different examples."""
    
    print("=" * 60)
    print("GRASSLEARN DYNAMIC PROGRAMMING ALGORITHM")
    print("=" * 60)
    
    # Test case 1
    print("\nTEST CASE 1:")
    time_needed1 = [20, 10, 5, 100, 2, 1]
    points1 = [10, 4, 5, 20, 4, 1]
    target1 = 15
    
    print(f"Time needed: {time_needed1}")
    print(f"Points:      {points1}")
    print(f"Target points: {target1}")
    
    MinMinutes1, min_time1 = algo(time_needed1, points1, target1)
    print_MinMinutes_table(MinMinutes1, target1, len(time_needed1))
    
    if min_time1 == float('inf'):
        print(f"\nResult: Impossible to achieve {target1} points")
    else:
        print(f"\nMinimum time needed: {min_time1} minutes")
        solution1 = find_optimal_solution(MinMinutes1, time_needed1, points1, target1)
        print(f"Questions to answer: {[q+1 for q in solution1]} (1-indexed)")
        total_points = sum(points1[q] for q in solution1)
        total_time = sum(time_needed1[q] for q in solution1)
        print(f"Total points earned: {total_points}")
        print(f"Total time spent: {total_time} minutes")
    
    # Test case 2
    print("\n" + "=" * 60)
    print("\nTEST CASE 2:")
    time_needed2 = [5, 3, 8, 2, 4]
    points2 = [3, 2, 5, 1, 3]
    target2 = 8
    
    print(f"Time needed: {time_needed2}")
    print(f"Points:      {points2}")
    print(f"Target points: {target2}")
    
    MinMinutes2, min_time2 = algo(time_needed2, points2, target2)
    print_MinMinutes_table(MinMinutes2, target2, len(time_needed2))
    
    if min_time2 == float('inf'):
        print(f"\nResult: Impossible to achieve {target2} points")
    else:
        print(f"\nMinimum time needed: {min_time2} minutes")
        solution2 = find_optimal_solution(MinMinutes2, time_needed2, points2, target2)
        print(f"Questions to answer: {[q+1 for q in solution2]} (1-indexed)")
        total_points = sum(points2[q] for q in solution2)
        total_time = sum(time_needed2[q] for q in solution2)
        print(f"Total points earned: {total_points}")
        print(f"Total time spent: {total_time} minutes")


def main():
    test_examples()


if __name__ == "__main__":
    main()