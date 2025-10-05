countries_temperature = [
    ['Thailand', [75.2, 77, 78.8, 73.4, 68, 75.2, 77]],
    ['Germany', [57.2, 55.4, 59, 59, 53.6]],
    ['Russia', [35.6, 37.4, 39.2, 41, 42.8, 39.2, 35.6]],
    ['Poland', [50, 50, 53.6, 57.2, 55.4, 55.4]]
]

print("Средняя температура в странах:")

for country_data in countries_temperature:
    country = country_data[0]
    temperatures_f = country_data[1]
    temperatures_c = []
    for temp_f in temperatures_f:
        temp_c = (temp_f - 32) * 5 / 9
        temperatures_c.append(temp_c)
    average_c = sum(temperatures_c) / len(temperatures_c)
    print(f"{country} - {average_c:.1f} С")
