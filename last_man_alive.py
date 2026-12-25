people = list(range(1, 101))
eliminate = []
 
while len(people) > 10:
    for i in range(2,104,3):
        try:
            eliminate.append(people[i])
        except IndexError:
            played = people[:i-2]
            try:
                nonplayed = people[i-2:]
            except:
                nonplayed = []
            people = [x for x in people if x not in eliminate]
            people = nonplayed + people
            i = 2
       
print(people)
print("Game complete")