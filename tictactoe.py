import math
import copy


X = "X"
O = "O"
EMPTY = None


def initial_state():

    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    if terminal(board):
        return X
    xcount=0
    Ocount=0
    for i in range(0,3):
        for j in range(0,3):
            if(board[i][j] == O) :
                Ocount+=1
            if(board[i][j]==X) :
                xcount+=1
    if(Ocount>=xcount):
        return X
    else:
        return O



def actions(board):
        a=set()
        for i in range(0,3):
            for j in range(0,3):
                if(board[i][j]==EMPTY):
                    a.add((i,j))
        return a

def result(board, action):
    testboard = copy.deepcopy(board)
    item = player(testboard)
    if action not in actions(board):
        raise ValueError("Invalid action")
    testboard[action[0]][action[1]] = item
    return testboard


def winner(board):
    for i in range(0,3):
        if(board[i][0] == board[i][1] == board[i][2]==X) :
            return X
    for i in range(0,3):
        if(board[0][i] == board[1][i] == board[2][i]==X) :
            return X
    for i in range(0,3):
        if(board[0][0] == board[1][1] == board[2][2]==X) :
            return X
    for i in range(2,-1,-1):
        if(board[2][0] == board[1][1] == board[0][2]==X) :
            return X
    for i in range(0,3):
        if(board[i][0] == board[i][1] == board[i][2]==O) :
            return O
    for i in range(0,3):
        if(board[0][i] == board[1][i] == board[2][i]==O) :
            return O
    for i in range(0,3):
        if(board[0][0] == board[1][1] == board[2][2]==O) :
            return O
    for i in range(2,-1,-1):
        if(board[2][0] == board[1][1] == board[0][2]==O) :
            return O

    return None


def terminal(board):
    if(winner(board) == X or winner(board) == O):
        return True
    for i in range(0,3):
        for j in range(0,3):
            if(board[i][j] == EMPTY) :
                return False
    for i in range(0,3):
        if(board[i][0] == board[i][1] == board[i][2]) :
            return True
    for i in range(0,3):
        if(board[0][i] == board[1][i] == board[2][i]) :
            return True
    for i in range(0,3):
        if(board[0][0] == board[1][1] == board[2][2]) :
            return True
    for i in range(2,-1,-1):
        if(board[2][0] == board[1][1] == board[0][2]) :
            return True
    return True


def utility(board):
    if( winner(board)== X):
        return 1
    elif( winner(board)== O):
        return -1
    elif( winner(board)== None):
        return 0


def minimax(board):
    if terminal(board):
        return None


    if (player(board) == X):
        best_score = -100
        best_move = None
        for action in actions(board):
            # Find the score for this action by seeing what the minimizer (O) would do in response
            score = min_value(result(board, action))
            # If this action gives a better score than any we've seen so far, update our best move
            if score >= best_score:
                best_score = score
                best_move = action
        return best_move

    else:
        best_score = 100
        best_move = None
        for action in actions(board):
            # Find the score for this action by seeing what the maximizer (X) would do in response
            score = max_value(result(board, action))
            # If this action gives a better (lower) score, update our best move
            if score <= best_score:
                best_score = score
                best_move = action
        return best_move


def max_value(board):

    if terminal(board):
        return utility(board)

    # Recursive Step: Find the maximum value by checking all possible subsequent moves.
    v = -100
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    """
    Returns the lowest possible utility achievable from a given board.
    """
    # Base Case: If the board is a terminal state, return its utility.
    if terminal(board):
        return utility(board)

    # Recursive Step: Find the minimum value by checking all possible subsequent moves.
    v = 100
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v
