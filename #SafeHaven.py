#SAFEHAVEN Program

##Sample data for shelters
#Used a list of dictionaries to store shelter information
shelters = [
    {"Name": "Thuthuzela House", 
     "Area": "Soweto", 
     "Total_beds": 20, 
     "Beds_available": 3, 
     "Contact": "011 555 0101"},
    {"Name": "Ikhaya Lethemba", 
     "Area": "Johannesburg CBD", 
     "Total_beds": 35, 
     "Beds_available": 0, 
     "Contact": "011 555 0202"},
    {"Name": "Boitumelo Shelter", 
     "Area": "Tembisa", 
     "Total_beds": 15, 
     "Beds_available": 7, 
     "Contact": "011 555 0303"},
    {"Name": "Ubuntu Women's Centre", 
     "Area": "Pretoria North", 
     "Total_beds": 25, 
     "Beds_available": 2, 
     "Contact": "012 555 0404"},
    {"Name": "Phumulani Safe House", 
     "Area": "Vosloorus", 
     "Total_beds": 12, 
     "Beds_available": 5, 
     "Contact": "011 555 0505"}
]

#Sample data for incidents
#List of dictionaries used to store data
incidents = [
    {"ID": "GBV-001", 
     "DATE": "2025-03-01", 
     "AREA": "Soweto", 
     "TYPE": "Physical assault", 
     "STATUS": "Open", 
     "SHELTER": "Thuthuzela House"},
    {"ID": "GBV-002", 
     "DATE": "2025-03-02", 
     "AREA": "Tembisa", 
     "TYPE": "Stalking", 
     "STATUS": "Closed", 
     "SHELTER": "Boitumelo Shelter"},
    {"ID": "GBV-003", 
     "DATE": "2025-03-05", 
     "AREA": "Johannesburg CBD", 
     "TYPE": "Sexual assault", 
     "STATUS": "Open", 
     "SHELTER": "None - full"},
    {"ID": "GBV-004", 
     "DATE": "2025-03-07", 
     "AREA": "Vosloorus", 
     "TYPE": "Domestic violence", 
     "STATUS": "Open", 
     "SHELTER": "Phumulani Safe House"},
    {"ID": "GBV-005", 
     "DATE": "2025-03-10", 
     "AREA": "Pretoria North", 
     "TYPE": "Harassment", 
     "STATUS": "Closed", 
     "SHELTER": "Ubuntu Women's Centre"},
    {"ID": "GBV-006", 
     "DATE": "2025-03-14", 
     "AREA": "Soweto", 
     "TYPE": "Physical assault", 
     "STATUS": "Open", 
     "SHELTER": "None - full"},
    {"ID": "GBV-007", 
     "DATE": "2025-03-18", 
     "AREA": "Tembisa", 
     "TYPE": "Domestic violence", 
     "STATUS": "Open", 
     "SHELTER": "Boitumelo Shelter"},
    {"ID": "GBV-008", 
     "DATE": "2025-03-22", 
     "AREA": "Vosloorus", 
     "TYPE": "Sexual assault", 
     "STATUS": "Open", 
     "SHELTER": "None - full"}
]



##Functions used in the program

#Function to view all shelters
def view_all_shelters():
    for shelter in shelters:
        print(f"""
              Shelter Name: {shelter['Name']}
              Area: {shelter['Area']}
              Total Beds: {shelter['Total_beds']}
              Beds Available: {shelter['Beds_available']}
              Contact: {shelter['Contact']}
              """)
        
#Function to generate summary report
def generate_summary_report(incident_log):
    total_incidents = len(incident_log)
    open_cases = 0
    closed_cases = 0
    area_count = {}
    shelter_assignments = {}

    print('\nHIGH PRIORITY INCIDENTS')
    for incident in incident_log:
        if incident["STATUS"] == "Open":
            open_cases += 1
        elif incident["STATUS"] == "Closed":
            closed_cases += 1

        area = incident["AREA"]
        if area in area_count:
            area_count[area] += 1
        else:
            area_count[area] = 1
        
        if incident["STATUS"] == "Open" and (
            incident["TYPE"] == "Physical assault" or 
            incident["TYPE"] == "Sexual assault" or 
            incident["TYPE"] == "Domestic violence"
        ):
            print(f"{incident['ID']} - {incident['TYPE']} in {incident['AREA']}")

    print("\nSUMMARY REPORT")
    print(f"Total Incidents: {total_incidents}")
    print(f"Open Cases: {open_cases}")
    print(f"Closed Cases: {closed_cases}")
    print("Incidents by Area:")
    for area, count in area_count.items():
        print(f"{area}: {count}")


#Function to find avaible shelters based on area
def find_available_shelters(search_area):
    print(f"\nSearching for available beds in {search_area}")
    found = False
    for shelter in shelters:
        if shelter["Area"].lower() == search_area.lower() and shelter["Beds_available"] > 0:
            print(f"{shelter['Name']} - Beds Available: {shelter['Beds_available']} - Contact: {shelter['Contact']}")
            found = True
    if not found:
        print("No available beds found in this area.")


#Function log new incident and update bed count
def log_new_incident():
    print("=" * 30)
    print("Log New Incident")
    print("=" * 30)
    incident_ID = input("Enter ID (e.g., GBV-009): ")
    date = input("Enter Date (YYYY-MM-DD): ")
    area = input("Enter Area: ").title() #Standardising input
    incident_type = input("Enter Type: ").title()
    status = input("Enter Status (Open/Closed): ").title()
    
    shelter_choice = input("Assign to a shelter? (Enter Name or 'None'): ").title()
    if shelter_choice != "None":
        success = bed_count_update(shelter_choice, "assign")
        if not success:
            print(f"Warning: Shelter full or not found.")
    
    new_report = {
        "ID": incident_ID, "DATE": date, "AREA": area, 
        "TYPE": incident_type, "STATUS": status, "SHELTER": shelter_choice
    }
    incidents.append(new_report)
    print(f"Incident {incident_ID} logged successfully!")

#Function to monitor bed count when survivors arrive or leave
def bed_count_update(shelter_name, action):
    for shelter in shelters:
        if shelter["Name"].lower() == shelter_name.lower():
            if action == "assign" and shelter["Beds_available"] > 0:
                shelter["Beds_available"] -= 1
                return True
            elif action == "release" and shelter["Beds_available"] < shelter["Total_beds"]:
                shelter["Beds_available"] += 1
                return True
    return False




#SafeHaven Menu
while True: #this loops until the user chooses an option
        print("\nWelcome to SafeHaven!")
        print("1. Log New Incident")
        print("2. View All Shelters")
        print("3. Search for Bed Availability")
        print("4. Generate Daily Summary Report")
        print("5. Exit System")

        choice = input("\nPlease select an option (1-5): ")
    
        if choice == '1':
            # Code to log new incident
            log_new_incident()
            
        elif choice == '2':
            # Code to view all shelters
            view_all_shelters()
            
        elif choice == '3':
            # Code to search for bed availability
            search_area = input("Enter area to search: ")
            find_available_shelters(search_area)
            
        elif choice == '4':
            # Code to generate daily summary report
            generate_summary_report(incidents)
            
        elif choice == '5':
            print("Exiting SafeHaven. Goodbye!")
            break #Stops the loop and exits the program
        else:
            print("Invalid option, please try again.")