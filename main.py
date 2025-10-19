from pyscript import display


#String: Name of the restaurant
restaurant_name="Éclat Nocturne"

#String: Owner of the restaurant
owner="Samantha Angela Ferrer"

#Int: Year of the restaurant established
year_since= 1997


#Float
tax_rate= 0.08


delivery= True
dine_in= True
take_out= True


#List: Name of products on the menu
product_names= [ "Scallops with Citrus" ,
    "Duck Liver Pâté" ,
    "Beet Salad" ,
    "Tuna Tartare" ,
    "Burrata with Tomato" ,
    "Lobster Bisque" ,
    "Mushroom Broth" ,
    "Pear & Arugula" ,
    "French Onion Soup" ,
    "Caesar Salad" ,
    "Wagyu Steak" ,
    "Duck with Orange" ,
    "Sea Bass with Miso" ,
    "Truffle Risotto" ,
    "Lamb Chops with Rosemary" ,
    "Crème Brûlée Trio" ,
    "Chocolate Soufflé" ,
    "Lemon Panna Cotta" ,
    "Tiramisu" ,
    "Mango Pavlova" ]


#Tuple: Business operating hours
business_hours=("10:00AM", "11:00PM")


#Dictionary: Menu items and their prices
menu={
    "Scallops with Citrus" : 780,
    "Duck Liver Pâté" : 950,
    "Beet Salad" : 620,
    "Tuna Tartare" : 720,
    "Burrata with Tomato" : 680,
    "Lobster Bisque" : 720,
    "Mushroom Broth" : 580,
    "Pear & Arugula" : 550,
    "French Onion Soup" : 600,
    "Caesar Salad" : 580,
    "Wagyu Steak" : 3200,
    "Duck with Orange" : 1850,
    "Sea Bass with Miso" : 2150,
    "Truffle Risotto" : 1450,
    "Lamb Chops with Rosemary" : 2450,
    "Crème Brûlée Trio" : 620,
    "Chocolate Soufflé" : 690,
    "Lemon Panna Cotta" : 580,
    "Tiramisu" : 650,
    "Mango Pavlova" : 600
}


#Set: Common allergens present
common_allergens= {"gluten", "Dairy", "Nuts"}


display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since: {year_since}", target="since")


display(f"LUMÉ – FINE DINING MENU", target="heading1")


display(product_names[0], target="prod1")
display(f"P{menu['Scallops with Citrus']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Duck Liver Pâté']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Beet Salad']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Tuna Tartare']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Burrata with Tomato']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Lobster Bisque']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Mushroom Broth']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Pear & Arugula']:.2f}", target="price8")

display(product_names[8], target="prod9")
display(f"P{menu['French Onion Soup']:.2f}", target="price9")

display(product_names[9], target="prod10")
display(f"P{menu['Caesar Salad']:.2f}", target="price10")

display(product_names[10], target="prod11")
display(f"P{menu['Wagyu Steak']:.2f}", target="price11")

display(product_names[11], target="prod12")
display(f"P{menu['Duck with Orange']:.2f}", target="price12")

display(product_names[12], target="prod13")
display(f"P{menu['Sea Bass with Miso']:.2f}", target="price13")

display(product_names[13], target="prod14")
display(f"P{menu['Truffle Risotto']:.2f}", target="price14")

display(product_names[14], target="prod15")
display(f"P{menu['Lamb Chops with Rosemary']:.2f}", target="price15")

display(product_names[15], target="prod16")
display(f"P{menu['Crème Brûlée Trio']:.2f}", target="price16")

display(product_names[16], target="prod17")
display(f"P{menu['Chocolate Soufflé']:.2f}", target="price17")

display(product_names[17], target="prod18")
display(f"P{menu['Lemon Panna Cotta']:.2f}", target="price18")

display(product_names[18], target="prod19")
display(f"P{menu['Tiramisu']:.2f}", target="price19")

display(product_names[19], target="prod20")
display(f"P{menu['Mango Pavlova']:.2f}", target="price20")


