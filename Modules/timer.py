# modules/timer.py

import time


def countdown_timer():
    try:
        seconds = int(input("Enter time in seconds: "))
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            timer = f"{mins:02d}:{secs:02d}"
            print(timer, end="\r")
            time.sleep(1)
            seconds -= 1

        print("\nTime's up!")

    except ValueError:
        print("Invalid input! Please enter a number.")


def stopwatch():
    input("Press ENTER to start the stopwatch...")
    start_time = time.time()

    input("Press ENTER to stop the stopwatch...")
    end_time = time.time()

    elapsed = end_time - start_time
    print(f"Elapsed time: {round(elapsed, 2)} seconds")


def run_timer():
    while True:
        print("\n===== TIMER & STOPWATCH =====")
        print("1. Countdown Timer")
        print("2. Stopwatch")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            countdown_timer()

        elif choice == "2":
            stopwatch()

        elif choice == "3":
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
 run_timer()