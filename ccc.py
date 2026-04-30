from datetime import datetime

def latest_non_conflict(jobs, i):
    for j in range(i-1, -1, -1):
        if jobs[j][3] <= jobs[i][2]:
            return j
    return -1

def schedule_jobs(jobs):
    jobs.sort(key=lambda x: x[3])
    n = len(jobs)
    dp = [0] * n
    dp[0] = jobs[0][4]

    for i in range(1, n):
        incl = jobs[i][4]
        l = latest_non_conflict(jobs, i)
        if l != -1:
            incl += dp[l]
        dp[i] = max(incl, dp[i-1])

    result = []
    i = n - 1
    while i >= 0:
        incl = jobs[i][4]
        l = latest_non_conflict(jobs, i)
        if l != -1:
            incl += dp[l]

        if incl > (dp[i-1] if i > 0 else 0):
            result.append(jobs[i])
            i = l
        else:
            i -= 1

    result.reverse()
    return dp[-1], result

jobs = []

while True:
    print("\n1. Add Job")
    print("2. Show Optimal Schedule")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        company = input("Company Name: ").strip()
        role = input("Role: ").strip()

        start_input = input("Start (YYYY-MM-DD HH:MM): ").strip()
        end_input = input("End (YYYY-MM-DD HH:MM): ").strip()

        try:
            profit = int(input("Profit: ").strip())
            start = datetime.strptime(start_input, "%Y-%m-%d %H:%M")
            end = datetime.strptime(end_input, "%Y-%m-%d %H:%M")
        except:
            print("Invalid input format. Try again.")
            continue

        if end <= start:
            print("End time must be after start time.")
            continue

        jobs.append((company, role, start, end, profit))
        print("Job added")

    elif choice == "2":
        if not jobs:
            print("No jobs available")
        else:
            max_profit, selected_jobs = schedule_jobs(jobs)
            print("\nMaximum Profit:", max_profit)
            print("\nSelected Jobs:")
            for j in selected_jobs:
                print(f"Company: {j[0]}, Role: {j[1]}")
                print(f"Start: {j[2].strftime('%Y-%m-%d %H:%M')}, End: {j[3].strftime('%Y-%m-%d %H:%M')}, Profit: {j[4]}")
                print("-" * 40)

    elif choice == "3":
        break

    else:
        print("Invalid choice")