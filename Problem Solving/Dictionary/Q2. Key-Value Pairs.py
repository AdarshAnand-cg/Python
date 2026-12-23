# Create a dictionary of five countries and their capitals. Use items() and a loop to print each pair as The capital of India is New Delhi.

country_capital__dictionary = {
    "India":"New Delhi",
    "Brunei":"Banderseri",
    "Maldives":"Male",
    "Sri Lanka":"Thiruvananthpuram",
    "Luxemborg": "Luxemborg"
}
for countries,capitals in country_capital__dictionary.items():
    print(f"The capital of {countries} is {capitals}")