# CASE STUDY GROUP ASSIGNMENT 
South Africa has one of the highest rates of gender-based violence in the world. Every 3 hours a woman is
killed by an intimate partner. The country recorded over 10 000 reported rapes in a single quarter in 2023 —
and experts believe the true number is far higher because most incidents go unreported.
Survivors seeking help often face a fragmented system: shelters are full, hotlines are overwhelmed, and
there is no central way for a social worker or community volunteer to quickly find available resources near a
survivor in crisis. Technology cannot solve GBV — but it can reduce the time it takes to connect a person in
danger to help.

# SITUATION
You have been approached by an NGO called SafeHaven that operates a network of shelters across Gauteng.
They currently manage incident reports, shelter capacity, and survivor records using pen and paper. A social
worker in the field has no way to instantly check which shelter has a bed available or how many incidents
have been logged in a specific area this month.
SafeHaven has asked your team to design and build a Python-based prototype of a digital reporting and
shelter allocation system. It does not need to connect to the internet. It just needs to work as a console
program that a social worker can run on any laptop.

# mulberry-pi coded functions:
* bed_count_update(shelter_name, action)
    purpose: Update shelter bed count when survivor has been placed in shelter and/or when they leave the shelter
    
* find_available_shelters(search_area)
    purpose: Social Worker(s) is able to search the area for shelters 
