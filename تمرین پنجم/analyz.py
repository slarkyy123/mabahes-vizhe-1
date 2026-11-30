from datetime import datetime
from collections import defaultdict

# Store login information
login_data = []


# Add login record
def add_login():

    print("\nEnter login information")
    print("Example: 2026-11-30 08:30")

    username = input("Username: ")
    login_time = input("Login time: ")

    try:
        login_datetime = datetime.strptime(
            login_time,
            "%Y-%m-%d %H:%M"
        )

        login_data.append({
            "username": username,
            "time": login_datetime
        })

        print("Login record added successfully!")

    except ValueError:
        print("Invalid date format!")


# Group login records by date
def group_by_date():

    daily_data = defaultdict(lambda: defaultdict(list))

    for record in login_data:

        username = record["username"]
        login_time = record["time"]

        date = login_time.date()

        daily_data[date][username].append(login_time)

    return daily_data


# Count logins for each user
def show_login_counts():

    daily_data = group_by_date()

    for date, users in sorted(daily_data.items()):

        print(f"\nDate: {date}")

        for username, times in sorted(users.items()):

            print(f"{username}: {len(times)} logins")


# Show unique users per day
def show_unique_users():

    daily_data = group_by_date()

    for date, users in sorted(daily_data.items()):

        unique_users = list(users.keys())

        print(f"\nDate: {date}")
        print(f"Unique users: {len(unique_users)}")
        print("Users:", ", ".join(sorted(unique_users)))


# Show users who logged in only once
def show_single_login_users():

    daily_data = group_by_date()

    for date, users in sorted(daily_data.items()):

        print(f"\nDate: {date}")
        found = False

        for username, times in sorted(users.items()):

            if len(times) == 1:
                print(username)
                found = True

        if not found:
            print("No users found!")


# Show users with more than 3 logins
# Calculate time intervals between logins
def show_frequent_users():

    daily_data = group_by_date()

    for date, users in sorted(daily_data.items()):

        print(f"\nDate: {date}")

        found = False

        for username, times in sorted(users.items()):

            if len(times) > 3:

                found = True

                print(f"\nUsername: {username}")
                print(f"Total logins: {len(times)}")

                times.sort()

                for i in range(1, len(times)):

                    difference = times[i] - times[i - 1]

                    minutes = int(
                        difference.total_seconds() / 60
                    )

                    print(
                        f"Login {i} to Login {i + 1}: "
                        f"{minutes} minutes"
                    )

        if not found:
            print("No users with more than 3 logins!")


# Main menu
while True:

    print("\n===== Login Management System =====")

    print("1. Add Login Record")
    print("2. Show Login Counts")
    print("3. Show Unique Users Per Day")
    print("4. Show Users With Only One Login")
    print("5. Show Users With More Than 3 Logins")
    print("6. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_login()

    elif choice == "2":
        show_login_counts()

    elif choice == "3":
        show_unique_users()

    elif choice == "4":
        show_single_login_users()

    elif choice == "5":
        show_frequent_users()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")