import csv
import matplotlib.pyplot as plt

FILENAME = 'data.csv'

TIME_SLOTS = ['8 to 10', '10 to 12', '1 to 2', '2 to 4']

def show_initial_voter_data():
    total_voters = 500
    male_voters = 300
    female_voters = 200
    print("Initial Voter Data:")
    print(f"Total Voters: {total_voters}")
    print(f"Male Voters: {male_voters}")
    print(f"Female Voters: {female_voters}")

def analyze_data():
    print("\nAvailable Slots:")
    for i in range(len(TIME_SLOTS)):
        print(f"{i+1}. {TIME_SLOTS[i]}")

    slot_choice = int(input("Select the slot (1-4) to analyze data: ")) - 1
    if 0 <= slot_choice < len(TIME_SLOTS):
        slot = TIME_SLOTS[slot_choice]
    else:
        print("Invalid choice! Please select a valid slot.")
        return

    with open(FILENAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Slot'] == slot:
                total_voters = int(row['Total Voters'])
                male_voters = int(row['Male Voters'])
                female_voters = int(row['Female Voters'])
                voted = int(row['Voted'])

                print(f"\nVoting Analysis for Slot: {slot}")
                print(f"Total Voters: {total_voters}")
                print(f"Male Voters: {male_voters}")
                print(f"Female Voters: {female_voters}")
                print(f"Voted: {voted}")

                labels = ['Male Voters', 'Female Voters', 'Voted']
                values = [male_voters, female_voters, voted]
                plt.bar(labels, values, color=['blue', 'pink', 'green'])
                plt.title(f"Voting Data for Slot: {slot}")
                plt.xlabel('Category')
                plt.ylabel('Number of People')
                plt.show()
                break
        else:
            print(f"No data found for the selected slot '{slot}'.")

def overall_summary():
    print("\n--- Overall Summary ---")
    with open(FILENAME, mode='r') as file:
        reader = csv.DictReader(file)
        data = list(reader)

    highest_vote = max(data, key=lambda x: int(x['Voted']))
    lowest_vote = min(data, key=lambda x: int(x['Voted']))
    highest_male = max(data, key=lambda x: int(x['Male Voters']))
    lowest_male = min(data, key=lambda x: int(x['Male Voters']))
    highest_female = max(data, key=lambda x: int(x['Female Voters']))
    lowest_female = min(data, key=lambda x: int(x['Female Voters']))
    print(f"Highest Total Voting: {highest_vote['Voted']} in slot '{highest_vote['Slot']}'")
    print(f"Lowest Total Voting: {lowest_vote['Voted']} in slot '{lowest_vote['Slot']}'")
    print(f"Highest Male Voters: {highest_male['Male Voters']} in slot '{highest_male['Slot']}'")
    print(f"Lowest Male Voters: {lowest_male['Male Voters']} in slot '{lowest_male['Slot']}'")
    print(f"Highest Female Voters: {highest_female['Female Voters']} in slot '{highest_female['Slot']}'")
    print(f"Lowest Female Voters: {lowest_female['Female Voters']} in slot '{lowest_female['Slot']}'")
    
    # Bar chart for overall total voters
    total_male_voters = sum(int(row['Male Voters']) for row in data)
    total_female_voters = sum(int(row['Female Voters']) for row in data)
    labels = ['Male Voters', 'Female Voters']
    values = [total_male_voters, total_female_voters]
    plt.bar(labels, values, color=['blue', 'pink'])
    plt.title('Overall Male vs Female Voters')
    plt.xlabel('Category')
    plt.ylabel('Number of People')
    plt.show()

    # Bar chart for highest and lowest voting
    labels = ['Highest Voting', 'Lowest Voting']
    values = [int(highest_vote['Voted']), int(lowest_vote['Voted'])]
    plt.bar(labels, values, color=['green', 'red'])
    plt.title('Voting Comparison: Highest vs Lowest')
    plt.xlabel('Type')
    plt.ylabel('Number of Voters')
    plt.show()

    # Bar chart for highest male and highest female voters
    labels = ['Highest Male Voters', 'Highest Female Voters']
    values = [int(highest_male['Male Voters']), int(highest_female['Female Voters'])]
    plt.bar(labels, values, color=['blue', 'pink'])
    plt.title('Comparison: Highest Male vs Highest Female Voters')
    plt.xlabel('Category')
    plt.ylabel('Number of Voters')
    plt.show()

def main():
    show_initial_voter_data() 
    while True:
        print("\nMenu:")
        print("1.Analyze Data")
        print("2.Overall Summary")
        print("3.Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            analyze_data()
        elif choice == '2':
            overall_summary()
        elif choice == '3':
            print("Exiting.")
            break
        else:
            print("Invalid choice. Try again.")

main()
