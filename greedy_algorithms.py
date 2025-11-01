"""
Greedy Algorithms Implementation
Case Assignment 7 - Complexity Algorithm
"""

def coin_change_greedy():
    """Problem 1: Coin Change using Greedy Algorithm"""
    print("\n" + "="*50)
    print("COIN CHANGE PROBLEM")
    print("="*50)
    
    # Input amount of money
    amount = int(input("Enter the amount of money: "))
    
    # Input coin values
    coins_input = input("Enter list of coin values (e.g., 1000 500 200 100 50): ")
    coins = list(map(int, coins_input.split()))
    
    # Sort coins from big to small
    coins.sort(reverse=True)
    
    # Apply greedy algorithm
    coin_count = {}
    remaining = amount
    
    for coin in coins:
        if remaining >= coin:
            count = remaining // coin
            coin_count[coin] = count
            remaining -= count * coin
    
    # Display results
    print("\n--- Coin Change Results ---")
    print("Coin combinations used:")
    total_coins = 0
    for coin, count in coin_count.items():
        print(f"  {coin} x {count}")
        total_coins += count
    
    print(f"Total number of coins: {total_coins}")
    
    if remaining > 0:
        print(f"Note: {remaining} could not be converted with given coins")
    
    return coin_count, total_coins

def activity_selection_finish_time(activities):
    """Version 1: Activity selection based on finish time"""
    # Sort by finish time
    activities.sort(key=lambda x: x[2])
    
    selected = []
    last_finish = 0
    
    for activity in activities:
        if activity[1] >= last_finish:  # Start time >= last finish time
            selected.append(activity)
            last_finish = activity[2]
    
    return selected

def activity_selection_duration(activities):
    """Version 2: Activity selection based on duration"""
    # Sort by duration (finish - start)
    activities_with_duration = [(act[0], act[1], act[2], act[2]-act[1]) for act in activities]
    activities_with_duration.sort(key=lambda x: x[3])  # Sort by duration
    
    selected = []
    scheduled_times = set()
    
    for activity in activities_with_duration:
        name, start, finish, duration = activity
        conflict = False
        
        # Check for conflicts
        for time in range(start, finish):
            if time in scheduled_times:
                conflict = True
                break
        
        if not conflict:
            selected.append((name, start, finish))
            # Mark the times as scheduled
            for time in range(start, finish):
                scheduled_times.add(time)
    
    return selected

def solve_activity_selection():
    """Problem 2: Activity Selection Problem"""
    print("\n" + "="*50)
    print("ACTIVITY SELECTION PROBLEM")
    print("="*50)
    
    # Given activities: [name, start_time, finish_time]
    activities = [
        ['A', 1, 4],
        ['B', 3, 5],
        ['C', 0, 6],
        ['D', 5, 7],
        ['E', 3, 9],
        ['F', 5, 9],
        ['G', 6, 10],
        ['H', 8, 11],
        ['I', 8, 12],
        ['J', 2, 14],
        ['K', 12, 16]
    ]
    
    print("Available activities:")
    for activity in activities:
        print(f"  {activity[0]}: Start={activity[1]}, Finish={activity[2]}, Duration={activity[2]-activity[1]}")
    
    # Version 1: Based on finish time
    selected_finish = activity_selection_finish_time(activities.copy())
    print("\nVersion 1 - Based on finish time:")
    print("Selected activities:")
    for activity in selected_finish:
        print(f"  {activity[0]}: Start={activity[1]}, Finish={activity[2]}")
    print(f"Total activities selected: {len(selected_finish)}")
    
    # Version 2: Based on duration
    selected_duration = activity_selection_duration(activities.copy())
    print("\nVersion 2 - Based on duration:")
    print("Selected activities:")
    for activity in selected_duration:
        duration = activity[2] - activity[1]
        print(f"  {activity[0]}: Start={activity[1]}, Finish={activity[2]}, Duration={duration}")
    print(f"Total activities selected: {len(selected_duration)}")
    
    # Comparison
    print(f"\n--- Comparison ---")
    print(f"Finish-time strategy selected {len(selected_finish)} activities: {[act[0] for act in selected_finish]}")
    print(f"Duration strategy selected {len(selected_duration)} activities: {[act[0] for act in selected_duration]}")
    print(f"Same number of activities? {len(selected_finish) == len(selected_duration)}")
    
    return selected_finish, selected_duration

def sjf_scheduling(service_times):
    """Problem 3: Shortest Job First Scheduling"""
    # Sort by service time (shortest first)
    sorted_times = sorted(service_times)
    
    # Calculate waiting times and total time in system
    waiting_times = [0] * len(sorted_times)
    completion_times = [0] * len(sorted_times)
    
    completion_times[0] = sorted_times[0]
    total_time_in_system = completion_times[0]
    
    for i in range(1, len(sorted_times)):
        completion_times[i] = completion_times[i-1] + sorted_times[i]
        waiting_times[i] = completion_times[i-1]
        total_time_in_system += completion_times[i]
    
    average_time = total_time_in_system / len(sorted_times)
    
    return sorted_times, total_time_in_system, average_time, completion_times

def solve_sjf_scheduling():
    """Problem 3: SJF Scheduling Implementation"""
    print("\n" + "="*50)
    print("SHORTEST JOB FIRST SCHEDULING")
    print("="*50)
    
    # Given service times
    schedule = [5, 10, 3, 8, 2]
    print(f"Original service times: {schedule}")
    
    sorted_schedule, total_time, avg_time, completion_times = sjf_scheduling(schedule)
    
    print(f"\nSorted by shortest job first: {sorted_schedule}")
    print(f"Total time in system: {total_time}")
    print(f"Average time in system: {avg_time:.2f}")
    
    # Detailed calculation
    print("\nDetailed calculation:")
    current_time = 0
    for i, time in enumerate(sorted_schedule):
        current_time += time
        print(f"Job {i+1}: Service time = {time:2d}, Completion time = {current_time:2d}")

def main():
    """Main function to run all greedy algorithm solutions"""
    print("="*60)
    print("GREEDY ALGORITHMS - CASE ASSIGNMENT 7")
    print("="*60)
    
    while True:
        print("\nChoose a problem to solve:")
        print("1. Coin Change Problem")
        print("2. Activity Selection Problem") 
        print("3. Shortest Job First Scheduling")
        print("4. Run All Problems")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            coin_change_greedy()
        elif choice == '2':
            solve_activity_selection()
        elif choice == '3':
            solve_sjf_scheduling()
        elif choice == '4':
            coin_change_greedy()
            solve_activity_selection()
            solve_sjf_scheduling()
        elif choice == '5':
            print("Thank you for using Greedy Algorithms Solver!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()