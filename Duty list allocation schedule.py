import random
from collections import defaultdict

def get_list_input(prompt, item_type):
    """Get a list of items from user input."""
    print(f"\n{prompt}")
    print(f"(Enter {item_type} one per line. Type 'done' when finished)")
    items = []
    while True:
        item = input(f"Enter {item_type}: ").strip()
        if item.lower() == 'done':
            break
        if item:
            items.append(item)
        else:
            print("Empty input ignored. Continue or type 'done'.")
    return items

def allocate_duties(employees, duties, days):
    """
    Allocates duties to employees across multiple days with fair distribution.
    Tracks assignments to ensure balanced workload.
    """
    schedule = {}
    assignment_count = defaultdict(int)
    last_duty = {}
    
    for day in days:
        daily_allocation = {}
        available_employees = employees.copy()
        
        # Sort employees by assignment count (least assigned first)
        available_employees.sort(key=lambda e: assignment_count[e])
        
        for duty in duties:
            if available_employees:
                # Filter out employees who had this duty yesterday (if possible)
                preferred = [e for e in available_employees 
                           if last_duty.get(e) != duty]
                
                # If all employees had this duty yesterday, use all available
                pool = preferred if preferred else available_employees
                
                # Pick randomly from the filtered pool
                employee = random.choice(pool)
                available_employees.remove(employee)
                
                daily_allocation[duty] = employee
                assignment_count[employee] += 1
                last_duty[employee] = duty
            else:
                daily_allocation[duty] = 'Unassigned'
        
        schedule[day] = daily_allocation
    
    return schedule, assignment_count

def print_schedule(schedule, assignment_count=None):
    """Print the schedule in a readable format with summary statistics."""
    print("\n" + "=" * 60)
    print("WEEKLY DUTY SCHEDULE")
    print("=" * 60)
    
    for day, allocations in schedule.items():
        print(f"\n{day}:")
        print("-" * 40)
        for duty, employee in allocations.items():
            print(f"  {duty:15} → {employee}")
    
    if assignment_count:
        print("\n" + "=" * 60)
        print("WORKLOAD SUMMARY")
        print("=" * 60)
        for employee, count in sorted(assignment_count.items(), 
                                     key=lambda x: x[1], reverse=True):
            print(f"  {employee:15} : {count} duties")

def validate_inputs(employees, duties, days):
    """Validate that inputs are reasonable."""
    if not employees:
        print("❌ Error: No employees entered!")
        return False
    if not duties:
        print("❌ Error: No duties entered!")
        return False
    if not days:
        print("❌ Error: No days entered!")
        return False
    
    if len(employees) < len(duties):
        print(f"\n⚠  Warning: {len(duties)} duties but only {len(employees)} employees.")
        print(f"   Some duties will be 'Unassigned' each day.")
    
    return True

def use_default_data():
    """Provide default sample data."""
    employees = ["Alice", "Bob", "Charlie", "Diana", "Edward"]
    duties = ["Cleaning", "Cooking", "Security", "Gardening", "Maintenance"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", 
            "Saturday", "Sunday"]
    return employees, duties, days

def main():
    """Main program with user interaction."""
    print("=" * 60)
    print("         DUTY ALLOCATION SYSTEM")
    print("=" * 60)
    
    # Ask user for input method
    print("\nChoose input method:")
    print("1. Enter custom data")
    print("2. Use default sample data")
    
    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    if choice == '1':
        # Get user input
        employees = get_list_input("ENTER EMPLOYEES", "employee name")
        duties = get_list_input("ENTER DUTIES", "duty name")
        days = get_list_input("ENTER DAYS", "day name")
        
        # Validate inputs
        if not validate_inputs(employees, duties, days):
            print("\n❌ Cannot generate schedule with invalid inputs.")
            return
    else:
        # Use default data
        employees, duties, days = use_default_data()
        print("\n✓ Using default sample data...")
        print(f"  Employees: {', '.join(employees)}")
        print(f"  Duties: {', '.join(duties)}")
        print(f"  Days: {', '.join(days)}")
    
    # Generate schedule
    print("\n⏳ Generating schedule...")
    work_schedule, workload = allocate_duties(employees, duties, days)
    
    # Display results
    print_schedule(work_schedule, workload)
    
    print("\n" + "=" * 60)
    print("✓ Schedule generated successfully!")
    print("=" * 60)
    
    # Option to save or regenerate
    print("\nOptions:")
    print("1. Generate new schedule (different random allocation)")
    print("2. Exit")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    if choice == '1':
        main()

if _name_ == "_main_":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program terminated by user.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")