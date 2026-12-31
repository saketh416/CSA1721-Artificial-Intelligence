rooms = ['Dirty', 'Dirty']
position = 0

for i in range(2):
    print("Room", position + 1)

    if rooms[position] == 'Dirty':
        rooms[position] = 'Clean'
        print("Cleaned")

    position = 1 - position

print("Final Status:", rooms)
print("All Rooms Cleaned!")
