board=[[1,2,3],
       [4,5,6],
       [7,8,9]]


def print_board():
    print("\n",board[0],"\n",board[1],"\n",board[2])
print_board()


def x_turn():
    print("it's x turn choose your number:")
    number=int(input())
    if (number>=1 and number<=3 and type(board[0][number-1])is int) :
        board[0][number-1]="x"
    elif (number>=4 and number<=6 and type(board[1][number-4])is int):
        board[1][number-4]="x"
    elif(number>=7 and number<=9 and type(board[2][number-7])is int):
        board[2][number-7]="x"
    else:print("choose a valid number in the board")
        
        
def o_turn():
    print("it's o turn choose your number:")
    number=int(input())
    if (number>=1 and number<=3 and type(board[0][number-1])is int) :
        board[0][number-1]="o"
    elif (number>=4 and number<=6 and type(board[1][number-4])is int):
        board[1][number-4]="o"
    elif(number>=7 and number<=9 and type(board[2][number-7])is int):
        board[2][number-7]="o"
    else:print("choose a valid number in the board")


def is_someone_win():
    # checking lines
    for i in range(0,3):
        sx=0
        so=0
        for j in range(0,3):
            if(board[i][j]=="x"):
              sx=sx+1
            elif board[i][j]=="o":
                so=so+1
        if(sx==3):
            return "x wins"
        elif(so==3):
            return "o wins"
    # checking colums
    for i in range (0,3):
        sx=0
        so=0
        for j in range(0,3):
            if(board[j][i]=="x"):
                sx=sx+1
            elif board[j][i]=="o":
                so=so+1
        if(sx==3):
            return "x wins"
        elif(so==3):
            return "o wins"

    # checking first diagonal
    sx=0
    so=0
    for i in range(0,3):
        if(board[i][i]=="x"):
            sx=sx+1
        elif(board[i][i]=="o"):
            so=so+1
    if(sx==3):
        return "x wins"
    elif(so==3):
        return "o wins"
    
    # checking second diagonal
    sx = 0
    so = 0
    for i in range(0,3):
        if(board[i][len(board)-1-i]=="x"):
            sx=sx+1
        elif(board[i][len(board)-1-i]=="o"):
            so=so+1
    if(sx==3):
        return "x wins"
    elif(so==3):
        return "o wins"
    return False

def game_over():
    for i in range(0,3):
        for j in range(0,3):
            if type(board[i][j])is int:
                return False
    return True
            
x_to_play = True
while True:
    if x_to_play:
        x_turn()
        print_board()
        x_to_play = False
        
    else:
        o_turn()
        print_board()
        x_to_play=True
    
    message = is_someone_win()
    if message:
        print(message)
        break
    if game_over():
        print("no one win, draaaaaw !!")
        break
    


    
        




    
