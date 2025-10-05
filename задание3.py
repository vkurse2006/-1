boys = ['Vova', 'Andrei', 'Nikita',]
girls = ['Katya', 'Liza','Sasha']

if len(boys) != len(girls):
    print("Внимание, кто-то может остаться без пары")
else:
    boys_sorted = sorted(boys)
    girls_sorted = sorted(girls)
    
    print("Идеальные пары:")
    for i in range(len(boys_sorted)):
        print(f"{boys_sorted[i]} и {girls_sorted[i]}")
