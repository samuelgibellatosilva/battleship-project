

def welcoming_the_player_into_the_game(coordinates):
    print("-----Welcome to Battleship!-----")
    for positions in gameboard:
      for coordinates in positions:
           print(coordinates, end =" ")
      print()


def exit_game_function(attacking_position):
    if attacking_position.upper() == "Q":
        print("Your choose to quit the game, thanks for playing!")
        sys.exit(0)


def invalid_position(attacking_position):

    letter = attacking_position[0].upper()
    try:
        row = int(attacking_position[1:])
    except:
        row = -1
    if not ('A' <= letter <= 'J') or not (1 <= row <= 10):
        print(f"{attacking_position} is an invalid position")
        return False
    return True


def defining_new_coordinates(attacking_position, counter):
    attacking_position.upper()
    for positions, coordinates in interpreter.items():
        for positions, coordinates in interpreter.items():
            attacking_position = re.sub(rf"\b{positions}\b", str(coordinates), attacking_position)
    x_coordinate = attacking_position[1:2]
    y_coordinate = attacking_position[4:5]
    gameboard[int(x_coordinate)][int(y_coordinate)] = "X "

ship_location = {
    "A1": (0,0), "A2": (0,1), "A3": (0,2), "A4": (0,3), "A5": (0,4), "A6": (0,5), "A7": (0,6), "A8": (0,7), "A9": (0,8), "A10": (0,9),
    "B1": (1,0), "B2": (1,1), "B3": (1,2), "B4": (1,3), "B5": (1,4), "B6": (1,5), "B7": (1,6), "B8": (1,7), "B9": (1,8), "B10": (1,9),
    "C1": (2,0), "C2": (2,1), "C3": (2,2), "C4": (2,3), "C5": (2,4), "C6": (2,5), "C7": (2,6), "C8": (2,7), "C9": (2,8), "C10": (2,9),
    "D1": (3,0), "D2": (3,1), "D3": (3,2), "D4": (3,3), "D5": (3,4), "D6": (3,5), "D7": (3,6), "D8": (3,7), "D9": (3,8), "D10": (3,9),
    "E1": (4,0), "E2": (4,1), "E3": (4,2), "E4": (4,3), "E5": (4,4), "E6": (4,5), "E7": (4,6), "E8": (4,7), "E9": (4,8), "E10": (4,9),
    "F1": (5,0), "F2": (5,1), "F3": (5,2), "F4": (5,3), "F5": (5,4), "F6": (5,5), "F7": (5,6), "F8": (5,7), "F9": (5,8), "F10": (5,9),
    "G1": (6,0), "G2": (6,1), "G3": (6,2), "G4": (6,3), "G5": (6,4), "G6": (6,5), "G7": (6,6), "G8": (6,7), "G9": (6,8), "G10": (6,9),
    "H1": (7,0), "H2": (7,1), "H3": (7,2), "H4": (7,3), "H5": (7,4), "H6": (7,5), "H7": (7,6), "H8": (7,7), "H9": (7,8), "H10": (7,9),
    "I1": (8,0), "I2": (8,1), "I3": (8,2), "I4": (8,3), "I5": (8,4), "I6": (8,5), "I7": (8,6), "I8": (8,7), "I9": (8,8), "I10": (8,9),
    "J1": (9,0), "J2": (9,1), "J3": (9,2), "J4": (9,3), "J5": (9,4), "J6": (9,5), "J7": (9,6), "J8": (9,7), "J9": (9,8), "J10": (9,9)
}


interpreter = {
    "A1": (0,0), "A2": (0,1), "A3": (0,2), "A4": (0,3), "A5": (0,4), "A6": (0,5), "A7": (0,6), "A8": (0,7), "A9": (0,8), "A10": (0,9),
    "B1": (1,0), "B2": (1,1), "B3": (1,2), "B4": (1,3), "B5": (1,4), "B6": (1,5), "B7": (1,6), "B8": (1,7), "B9": (1,8), "B10": (1,9),
    "C1": (2,0), "C2": (2,1), "C3": (2,2), "C4": (2,3), "C5": (2,4), "C6": (2,5), "C7": (2,6), "C8": (2,7), "C9": (2,8), "C10": (2,9),
    "D1": (3,0), "D2": (3,1), "D3": (3,2), "D4": (3,3), "D5": (3,4), "D6": (3,5), "D7": (3,6), "D8": (3,7), "D9": (3,8), "D10": (3,9),
    "E1": (4,0), "E2": (4,1), "E3": (4,2), "E4": (4,3), "E5": (4,4), "E6": (4,5), "E7": (4,6), "E8": (4,7), "E9": (4,8), "E10": (4,9),
    "F1": (5,0), "F2": (5,1), "F3": (5,2), "F4": (5,3), "F5": (5,4), "F6": (5,5), "F7": (5,6), "F8": (5,7), "F9": (5,8), "F10": (5,9),
    "G1": (6,0), "G2": (6,1), "G3": (6,2), "G4": (6,3), "G5": (6,4), "G6": (6,5), "G7": (6,6), "G8": (6,7), "G9": (6,8), "G10": (6,9),
    "H1": (7,0), "H2": (7,1), "H3": (7,2), "H4": (7,3), "H5": (7,4), "H6": (7,5), "H7": (7,6), "H8": (7,7), "H9": (7,8), "H10": (7,9),
    "I1": (8,0), "I2": (8,1), "I3": (8,2), "I4": (8,3), "I5": (8,4), "I6": (8,5), "I7": (8,6), "I8": (8,7), "I9": (8,8), "I10": (8,9),
    "J1": (9,0), "J2": (9,1), "J3": (9,2), "J4": (9,3), "J5": (9,4), "J6": (9,5), "J7": (9,6), "J8": (9,7), "J9": (9,8), "J10": (9,9)
}


Row_A = ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10"]
Row_B = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"]
Row_C = ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]
Row_D = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10"]
Row_E = ["E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9", "E10"]
Row_F = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10"]
Row_G = ["G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10"]
Row_H = ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10"]
Row_I = ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9", "I10"]
Row_J = ["J1", "J2", "J3", "J4", "J5", "J6", "J7", "J8", "J9", "J10"]


gameboard = [["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10"],
             ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"],
             ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"],
             ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10"],
             ["E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9", "E10"],
             ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10"],
             ["G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10"],
             ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10"],
             ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9", "I10"],
             ["J1", "J2", "J3", "J4", "J5", "J6", "J7", "J8", "J9", "J10"]]


#ship_generating_list(gameboard)

welcoming_the_player_into_the_game(gameboard)

counter = 0
while counter != 100:
    attacking_position = input("Enter a position to attack(press Q to quit):")
    exit_game_function(attacking_position)
    if not invalid_position(attacking_position):
        continue
    defining_new_coordinates(attacking_position.upper(), counter)
    counter += 1
    for positions in gameboard:
        for coordinates in positions:
            print(coordinates, end=" ")
        print()




