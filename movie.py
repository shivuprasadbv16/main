import matplotlib.pyplot as plt
import csv

# Load data from CSV
box_office_data = {}
with open("box_office.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        box_office_data[row["Movie"]] = int(row["Revenue"])

# Ask user for multiple movies (comma-separated)
movies_input = input("Enter movie names separated by commas: ")
movies = [m.strip() for m in movies_input.split(",")]

# Collect revenues for valid movies
selected_movies = []
selected_revenues = []

for movie in movies:
    if movie in box_office_data:
        selected_movies.append(movie)
        selected_revenues.append(box_office_data[movie])
        print(f"{movie} earned ${box_office_data[movie]} million at the box office.")
    else:
        print(f"Sorry, {movie} not found in dataset.")

# Plot all selected movies together
if selected_movies:
    plt.figure(figsize=(10,6))
    plt.bar(selected_movies, selected_revenues, color="skyblue", edgecolor="black")
    plt.ylabel("Revenue (in millions USD)")
    plt.title("Box Office Revenue Comparison")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()