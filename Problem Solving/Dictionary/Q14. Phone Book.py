# Write a menu-driven program with these options: search a contact using get(), show all names using keys(), show all contacts using items(), delete all contacts using clear() and exit.

restaurent_stats = {
    "Aryan Kapoor" : "+91 7987675626",
    "Ashish Anand" : "+91 7987675626",
    "Priyanshu Raman" : "+91 7465675626",
    "Aisha Khan" : "+91 9983475098",
    "Sanket Raj" : "+91 8982412656",
    "Amulya Kashyap" : "+91 9989605056",
    "Namrata Thakur" : "+91 9135660861"
}

for names in restaurent_stats.keys():
    print(names)

for i,j in restaurent_stats.items():
    print("Contact : ",j)

restaurent_stats.clear()
print(restaurent_stats)