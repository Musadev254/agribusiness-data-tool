import pandas as pd

# Dictionary to store farmer data
farmers = {}

def add_farmer():
    """Collects farmer details and stores them in the farmers dictionary."""
    name = input("Enter farmer's name: ").strip()
    age = input("Enter age: ").strip()
    location = input("Enter location: ").strip()
    crops = input("Enter crops farmed (comma-separated): ").strip()
    land_size = input("Enter land size in acres: ").strip()

    farmers[name] = {
        "Age": age,
        "Location": location,
        "Crops": [crop.strip() for crop in crops.split(",")],
        "Land Size (acres)": land_size
    }
    print(f"✅ Farmer '{name}' added successfully.\n")

def view_farmer():
    """Displays details of a farmer by name."""
    name = input("Enter farmer's name to view details: ").strip()
    if name in farmers:
        print(f"\nDetails for {name}:")
        for key, value in farmers[name].items():
            print(f"{key}: {value}")
    else:
        print("❌ Farmer not found.\n")

def export_to_excel():
    """Exports all farmer data to an Excel file."""
    df = pd.DataFrame.from_dict(farmers, orient='index')
    df.to_excel("farmers_data.xlsx", engine='openpyxl')
    print("📁 Data exported to 'farmers_data.xlsx'\n")

def main():
    """Main loop for the data capture tool."""
    while True:
        print("\n--- Agribusiness Data Tool ---")
        print("1. Add Farmer")
        print("2. View Farmer Details")
        print("3. Export to Excel")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_farmer()
        elif choice == "2":
            view_farmer()
        elif choice == "3":
            export_to_excel()
        elif choice == "4":
            print("👋 Exiting the tool. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()

