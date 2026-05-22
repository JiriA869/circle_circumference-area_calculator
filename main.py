import circle_property_calculator

# Prompt the user to input his value
radius = float(input("Zadej poloměr kruhu (cm): \n"))

# Calculate of circle area and circumference
area = circle_property_calculator.calculate_circle_area(radius)
circumference = circle_property_calculator.calculate_circle_circumference(radius)

# Display the results to the user
print(f"Obvod zadaného kruhu je: {circumference}\n"
      f"Jeho obsah je {area} cm^2")

