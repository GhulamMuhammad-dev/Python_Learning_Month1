# print("hello world")



# command=""

# print("1:Start \n 2:Stop")

# command=int(input("Enter the command  : "))

# if command==1:
#     print("Application starting ........")
# elif command==2:
#     print("Application Stopping ......")
# else:
#     print("Wrong command")



# match command:
#     case 1:
#         print("Application starting ........")
#     case 2:
#         print("Application stoping ........")
#     case x if x>2:
#         print("Why you are hitting wrong command")
#     case _ :
#          print("Wrong command")



# items=["Apple","Mango","Banana","pineapple"]


# match items:
#     case ["Ammo","Gun","Scope"]:
#         print("This player is holding weapons")
#     case[x,y,z,d]:
#         print(f"1:{x} 2:{y} 3:{z}")
#     case _:
#         print("Noting is Holding")



game_area=[300,300]

player_position=[100,200]


match player_position:
    case [0,0]:
        print("Player is at origin")
    case[x,y]:
        if x>game_area[0] and y>game_area[1]:
            print("Player is outside the game area")
        elif x<=game_area[0] and y>game_area[1]:
            print("Player is ouside from y axis")
        elif x>game_area[0] and y<=game_area[1]:
            print("Player is ouside from x axis")
        else:
            print(f"player is inside the game area x:{x} y:{y} ")
            
                