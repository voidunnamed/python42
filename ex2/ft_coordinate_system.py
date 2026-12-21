import math


def get_player_pos():
    values = [value.strip() for value in input(
        "Enter new coordinates as floats in format 'x,y,z': "
    ).split(",")]
    if len(values) != 3:
        print("Invalid syntax")
        return get_player_pos()

    coordinates = []
    for value in values:
        try:
            coordinates.append(float(value))
        except ValueError as error:
            print(f"Error on parameter '{value}': {error}")
            return get_player_pos()
    return (coordinates[0], coordinates[1], coordinates[2])


def calculate_distance_center(coord):
    if len(coord) != 3:
        raise ValueError("Coordinate must be a 3D tuple.")
    return math.sqrt(sum(x ** 2 for x in coord))

def calculate_distance(coord1, coord2):
    if len(coord1) != 3 or len(coord2) != 3:
        raise ValueError("Both coordinates must be 3D tuples.")
    return math.sqrt(sum((coord1[i] - coord2[i]) ** 2 for i in range(3)))


if __name__ == "__main__":
    print("Get a first set of coordinates")
    player_pos = get_player_pos()
    print(f"Got a first tuple: {player_pos}")
    print(f"It includes: X={player_pos[0]}, Y={player_pos[1]}, Z={player_pos[2]}")
    print(f"Distance to center: {calculate_distance_center(player_pos):.4f}")

    print("Get a second set of coordinates")
    second_player_pos = get_player_pos()
    distance = calculate_distance(player_pos, second_player_pos)
    print(f"Distance between the 2 sets of coordinates: {distance:.4f}")
