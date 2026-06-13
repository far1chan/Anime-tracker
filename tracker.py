import json
import os
def load_data():
    if os.path.exists("data.json"):
        with open("data.json","r") as f:
            return json.load(f)
    return[]

def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

def add_anime(data):
    name = input("Anime name: ")
    total = input("Total episodes: ")
    data.append({
        "name": name,
        "total_episodes": int(total),
        "watched": 0,
        "status": "watching",
        "rating": None
    })
    save_data(data)
    print(f"{name} added! ")


def view_list(data):
    if len(data) == 0:
        print("No anime added yet!")
        return
    print("\n Your Anime List")
    print("==================")
    for i, anime in enumerate(data, 1):
        rating = anime["rating"] if anime["rating"] else "not rated"
        print(f"{i}, {anime['name']} | {anime['watched']}/{anime['total_episodes']} eps | {anime['status']} | {rating}")


def update_progress(data):
    view_list(data)
    if len(data) == 0:
        return
    choice = int(input("\nWhich anime? (enter number): "))
    anime = data[choice - 1]
    current = int(input(f"Current episode (max {anime['total_episodes']}): "))
    if current > anime['total_episodes']:
        print("That's more than the total episodes!")
        return
    anime['watched'] = current
    if current == anime["total_episodes"]:
        anime["status"] = "completed"
        print("You finished it!")
    save_data(data)
    print(f"Updated {anime['name']} to episode{current}")


def rate_anime(data):
    view_list(data)
    if len(data) == 0:
        return
    choice = int(input("\nWhich anime?(enter number): " ))
    anime = data[choice - 1]
    rating = int(input("Rate it (1-10): "))
    if  rating < 1 or rating > 10:
         print("Rating must be between 1 to 10, bruhhh")
         return
    anime["rating"] = rating
    save_data(data)
    print(f" Rated {anime['name']} a {rating}\10!")
def show_menu():
    print("\n🎌 Anime Tracker")
    print("================")
    print("1. Add anime")
    print("2. View list")
    print("3. Update progress")
    print("4. Rate an anime")
    print("5. Exit")

def main():
    data = load_data()
    while True:
        show_menu()
        choice = input("\nChoose an option (1-5): ")

        if choice == "1":
            add_anime(data)
        elif choice == "2":
            view_list(data)
        elif choice == "3":
            update_progress(data)
        elif choice == "4":
            rate_anime(data)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid option, try again")

main()

