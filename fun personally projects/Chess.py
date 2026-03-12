# CHESS
"""
Problem: when there are 2 pieces of same type and can make the same move, that move would be differentiated between these 2. but if there are 3 pieces of same type that can make the same move then the
syntax would be incorrect but the game wont crash. fix: whenever there are 3 or more pieces of same type, the piece full location should be in the move (qf3g4) this will avoid any duplication from any
amount of queens on the board
TODO:
pawn promotion, en perseunt
implement all chess rules like check , check mate, pin, ...
add function to start game in any position
"""
COLLUMN_SIZE = 8
ROW_SIZE = 8


class ChessPiece:
    def __init__(self, color, type, location):
        self.color = color  ## String either B or W
        self.type = type    ## String R, B, N, K, Q, P
        self.location = GameAssistant.text_to_index(location)   #tuple of index on the board
        self.moved = False  ## this is for King and Rook to castle

    def __str__(self):
        if self.type == 'R': return '♜፧' if self.color == 'W' else '♖፧'
        elif self.type == 'B': return '♝፧' if self.color == 'W' else '♗፧'
        elif self.type == 'N': return '♞፧' if self.color == 'W' else '♘፧'
        elif self.type == 'K': return '♚፧' if self.color == 'W' else '♔፧'
        elif self.type == 'Q': return '♛፧' if self.color == 'W' else '♕፧'
        elif self.type == 'P': return '♟፧' if self.color == 'W' else '♙፧'

    def valid_move(self):
        #return a list of all valid move for this one piece (move Must be in lowercase)
        if self.type == 'P': return self.check_valid_PAWN()
        elif self.type == 'K': return self.check_valid_KING()
        elif self.type == 'R': return self.check_valid_ROOK()
        elif self.type == 'B': return self.check_valid_BISHOP()
        elif self.type == 'Q': return self.check_valid_QUEEN()
        elif self.type == 'N': return self.check_valid_KNIGHT()
        else: print('Error at Valid_move: no Piece found')

    def check_valid_KNIGHT(self):
        p_row, p_col = self.location
        valid_knight = []
        # Knight has 8 possible moves
        possible_move = [(2, 1), (2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2), (-2, 1), (-2, -1)]
        for row_adjust, col_adjust in possible_move:
            valid_knight = self.check_valid_assistant(p_row + row_adjust, p_col + col_adjust, valid_knight)
        # check if 2 knights can go to same square (duplicated moves)
        valid_knight = self.check_valid_assistant_3(valid_knight)

        return valid_knight

    def check_valid_QUEEN(self):
        '''
        rule implemented: just copied bishop and rook, so 8 directions
        '''
        valid_queen = []

        # 1 copying the rook
        row_go_up, col_go_up = (1, 0)
        row_go_left, col_go_left = (0, -1)
        row_go_right, col_go_right = (0, 1)
        row_go_down, col_go_down = (-1, 0)
        valid_queen = self.check_valid_assistant_2(row_go_up, col_go_up, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_left, col_go_left, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_right, col_go_right, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_down, col_go_down, valid_queen)

        # 2 copying the bishop
        row_go_up, row_go_down = (1, -1)
        col_go_right, col_go_left = (1, -1)
        valid_queen = self.check_valid_assistant_2(row_go_up, col_go_right, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_up, col_go_left, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_down, col_go_right, valid_queen)
        valid_queen = self.check_valid_assistant_2(row_go_down, col_go_left, valid_queen)

        # 3 check if 2 queens can go to same square (duplicated moves)
        valid_queen = self.check_valid_assistant_3(valid_queen)

        return valid_queen

    def check_valid_BISHOP(self):
        '''
        rule implemented: go 4 directions until hit border or any piece
        '''
        valid_bishop = []

        row_go_up, row_go_down = (1, -1)
        col_go_right, col_go_left = (1, -1)

        valid_bishop = self.check_valid_assistant_2(row_go_up, col_go_right, valid_bishop)
        valid_bishop = self.check_valid_assistant_2(row_go_up, col_go_left, valid_bishop)
        valid_bishop = self.check_valid_assistant_2(row_go_down, col_go_right, valid_bishop)
        valid_bishop = self.check_valid_assistant_2(row_go_down, col_go_left, valid_bishop)

        # check if 2 bishops can go to same square (duplicated moves)
        valid_bishop = self.check_valid_assistant_3(valid_bishop)

        return valid_bishop

    def check_valid_ROOK(self):
        '''
        rule implemented: go up down left right until hit border or any piece
        '''
        valid_rook = []

        row_go_up, col_go_up = (1, 0)
        row_go_left, col_go_left = (0, -1)
        row_go_right, col_go_right = (0, 1)
        row_go_down, col_go_down = (-1, 0)

        valid_rook = self.check_valid_assistant_2(row_go_up, col_go_up, valid_rook)
        valid_rook = self.check_valid_assistant_2(row_go_left, col_go_left, valid_rook)
        valid_rook = self.check_valid_assistant_2(row_go_right, col_go_right, valid_rook)
        valid_rook = self.check_valid_assistant_2(row_go_down, col_go_down, valid_rook)

        # check if 2 rooks can go to same square (duplicated moves)
        valid_rook = self.check_valid_assistant_3(valid_rook)

        return valid_rook

    def check_valid_KING(self):
        '''
        rule implemented: go 1 step if square free or has enemy piece
        also check if long/short catsle is valid
        '''
        p_row, p_col = self.location
        valid_king = []

        # check for valid castle
        if self.moved == False:
            #short catsle
            if ChessBoard.playing_board[p_row][p_col + 1].is_empty() \
                & ChessBoard.playing_board[p_row][p_col + 2].is_empty() \
                & (not ChessBoard.playing_board[p_row][p_col + 3].is_empty()):
                if ChessBoard.playing_board[p_row][p_col + 3].piece.moved == False:
                    valid_king.append('0 - 0')
            #long catsle
            if ChessBoard.playing_board[p_row][p_col - 1].is_empty() \
                & ChessBoard.playing_board[p_row][p_col - 2].is_empty() \
                & ChessBoard.playing_board[p_row][p_col - 3].is_empty() \
                & (not ChessBoard.playing_board[p_row][p_col - 4].is_empty()):
                if ChessBoard.playing_board[p_row][p_col - 4].piece.moved == False:
                    valid_king.append('0 - 0 - 0')

        # check for normal legal move
        possible_direction = [-1, 0, 1]
        for row in possible_direction:
            for col in possible_direction:
                if (row == 0 ) & (col == 0): continue
                valid_king = self.check_valid_assistant(p_row + row, p_col + col, valid_king)
        return valid_king

    def check_valid_PAWN(self):
        '''return list of string of valid moves of the pawn (lowercase e4)
        rule implemented: go 1 front if free, go 2 front if free and first move, take left/right if its an enemy piece
        '''
        direction = 1 if self.color == "W" else -1
        valid_pawn = []
        p_row, p_col = self.location
        front_one = (p_row + 1 * direction, p_col)
        front_two = (p_row + 2 * direction, p_col)
        front_left = (p_row + 1 * direction, p_col - 1)
        front_right = (p_row + 1 * direction, p_col + 1)

        # 1: check 2 squares in front
        if self.coord_is_in_range(front_one[0], front_one[1]):
            if ChessBoard.playing_board[front_one[0]][front_one[1]].is_empty():
                valid_pawn.append(GameAssistant.index_to_text(front_one[0], front_one[1]))
                if ((self.color == 'W') & (p_row == 1) or (self.color == 'B') & (p_row == 6)):
                    if ChessBoard.playing_board[front_two[0]][front_two[1]].is_empty():
                        valid_pawn.append(GameAssistant.index_to_text(front_two[0], front_two[1]))

        # 2: check left and right square
        col_dic = {0: 'a', 1: 'b', 2: 'c', 3: 'd', 4: 'e', 5: 'f', 6: 'g', 7: 'h'}
        temp = col_dic[self.location[1]] + 'x'  # result will be like exf3, bxc5
        if self.coord_is_in_range(front_left[0], front_left[1]):
            if not ChessBoard.playing_board[front_left[0]][front_left[1]].is_empty():
                if ChessBoard.playing_board[front_left[0]][front_left[1]].piece.color != self.color:
                    temp_full = temp + GameAssistant.index_to_text(front_left[0], front_left[1])
                    valid_pawn.append(temp_full)
        if self.coord_is_in_range(front_right[0], front_right[1]):
            if not ChessBoard.playing_board[front_right[0]][front_right[1]].is_empty():
                if ChessBoard.playing_board[front_right[0]][front_right[1]].piece.color != self.color:
                    temp_full = temp + GameAssistant.index_to_text(front_right[0], front_right[1])
                    valid_pawn.append(temp_full)
        return valid_pawn

    def check_valid_assistant(self, row, col, valid_piece):
        '''check: (this for any pieces except pawn because pawn can only takes pieces diagonally)
        1 whether a requested square index is in range of chess board. If yes then:
        2 Is that square empty OR is there an enemy piece on that square then it is a valid move
        3 add that move to the list of valid moves
        :param  row  the row and col of the square to be checked for legal move
        :param valid_piece the current list of the valid moves of current piece
        :return either the same list or list with 1 new legal move added'''
        if self.coord_is_in_range(row, col):
            if ChessBoard.playing_board[row][col].is_empty():
                temp = self.type.lower() + GameAssistant.index_to_text(row, col)  # 'k' + 'e2' = 'ke2'
                valid_piece.append(temp)
            elif ChessBoard.playing_board[row][col].piece.color != self.color:  # if theres an enemy piece
                temp = self.type.lower() + 'x' + GameAssistant.index_to_text(row, col)  # 'kxe2'
                valid_piece.append(temp)
        return valid_piece

    def check_valid_assistant_2(self, row_direction, col_direction, valid_piece):
        '''Helper method for Rook, Bishop and Queen to find all the legal moves in 1 direction at a time.
           Use row_direction, col_direction to control the direction of checking for legal moves
        :param row, col: current location of the piece on the board
        :param row_direction row direction that loop should go (1: up, 0: stay, -1: down)
        :param col_direction col direction for the loop to check (1: right, 0: stay, -1: left
        :param valid_piece list of valid moves of current piece
        :return updated list of valid moves
        '''
        row, col = self.location
        adjust_amount = 0
        while True:
            adjust_amount += 1
            row_adjust = adjust_amount * row_direction
            col_adjust = adjust_amount * col_direction
            len_old = len(valid_piece)

            valid_piece = self.check_valid_assistant(row + row_adjust, col + col_adjust, valid_piece)
            # If list size doesnt change XOR the last added move is a take move then all moves have been checked
            if len_old == len(valid_piece) or ((len_old != len(valid_piece)) & ('x' in valid_piece[-1])):
                break

        return valid_piece

    def check_valid_assistant_3(self, valid_piece):
        '''Pieces like knight, bishop, rook or queen can have more than 1 on the board, therefore there will be
        duplicated moves pieces of same type. The method diffentiate these moves (example: nfg1 & nhg1)
           :param valid_piece list of all valid moves of the current piece'''
        valid_move_dict = Game.valid_move_dict_W if Game.turn == 'W' else Game.valid_move_dict_B
        same_move = {}  # dictionary of all moves that are duplicated and the piece that can make that move
        # Find all duplicated move
        for move in valid_piece:
            for key in valid_move_dict.keys():
                if move == key:
                    same_move[key] = valid_move_dict[key]
        if len(same_move) != 0:
            for key, other_piece in same_move.items():
                # translate to locations on the board in form of g3, f2,...
                self_location = GameAssistant.index_to_text(self.location[0], self.location[1])
                other_location = GameAssistant.index_to_text(other_piece.location[0], other_piece.location[1])
                # if both pieces on the same column then remove the column value, else remove the row value
                if self_location[0] == other_location[0]:
                    self_location = self_location[1]
                    other_location = other_location[1]
                else:
                    self_location = self_location[0]
                    other_location = other_location[0]
                # the correct moves for both pieces
                self_move = key[0] + self_location + key[1::]
                other_move = key[0] + other_location + key[1::]

                # Correct the lists with new correct moves
                valid_move_dict.pop(key)
                valid_piece.remove(key)
                valid_move_dict[other_move] = other_piece
                valid_piece.append(self_move)
        return valid_piece

    def coord_is_in_range(self, row, col):
        '''check whether a coord given is in the board range
        :param 2 int of a coordination (2, 3)
        :return Boolean'''
        if (row < ROW_SIZE) & (row >= 0) & (col < COLLUMN_SIZE) & (col >= 0):
            return True
        else:
            return False


class Square:
    def __init__(self, color):
        self.color = color
        self.piece = 0

    def __str__(self):
        ''' return a string to print value of the square. This depends on
        color of square or whether theres a piece'''
        if self.is_empty():
            return '  ' if (self.color == 'W') else '፧፧፧፧፧'
        else:
            return str(self.piece)

    def is_empty(self):
        return True if self.piece == 0 else False

    def set_piece(self, *args):
        '''
        if no arg is given, this clear the square of pieces.
        If 1 arg is given, this set that piece on this square
        '''
        if len(args) == 0:
            self.piece = 0
        if len(args) == 1:
            self.piece = args[0]

class ChessBoard():
    '''this mother class contains all the variables that the other class will use and modify'''
    ROW_SIZE, COLLUMN_SIZE = (8, 8)
    col_name = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    row_name = ['1', '2', '3', '4', '5', '6', '7', '8']
    # 2D array of the board containing object Squares
    playing_board = [[0 for i in range(COLLUMN_SIZE)] for j in range(ROW_SIZE)]
    # Lists contains object chess piece
    white_piece = []
    black_piece = []

    def init_playing_board(self, r_num, c_num, counter):
        '''filling playing board with  squares'''
        self.playing_board[r_num][c_num] = Square('B' if (counter % 2 == 0) else 'W')
    def init_pieces_list(self, color, typ, loc):
        """ Fill the list of white and black pieces with Object Chesspieces """
        if color == 'W':
            self.white_piece.append(ChessPiece(color, typ, loc))
        else:
            self.black_piece.append(ChessPiece(color, typ, loc))

    def remove_piece_from_list(self, piece_ob):
        ''' remove piece from pieces list
        :param object of piece that needs to be removed from list'''
        if piece_ob in self.white_piece:
            self.white_piece.remove(piece_ob)
        else:
            self.black_piece.remove(piece_ob)

class Game(ChessBoard):
    '''main controller, responsible for setting up the game and process the gameplay'''
    turn = 'W' # Game starts with white
    valid_move_dict_W = {}
    valid_move_dict_B = {}

    def __init__(self):
        # Initialize pieces on default squares on the board
        self.initialize_pieces()
        self.initialize_square()

    def __str__(self):
        """Print the whole board with all pieces"""
        result = '\n\n'
        blank = ""  ## blank space to fill a square with dark or light color
        for r in range((self.ROW_SIZE) - 1, -1, -1):  ## rows go from 7 to 0 (because printing goes from top to bottom row)
            result += "     ⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜\n     "
            for c in range(self.COLLUMN_SIZE):
                squr = self.playing_board[r][c]
                if squr.color == "B":
                    blank = '፧፧፧፧፧'
                else:
                    blank = '  '
                result += "⎜" + blank + str(squr) + blank
            result += '⎜ ' + str(r + 1) + '\n'
        result += "     ⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜——————⎜\n" \
                  "        A      B      C      D      E      F      G      H      "

        return result

    def initialize_square(self):
        # filling playing board with  squares
        counter = 0  ## keep tracks of color of square
        for r_num, r_name in enumerate(self.row_name):
            for c_num, c_name in enumerate(self.col_name):
                self.init_playing_board(r_num, c_num, counter)
                counter += 1
            counter += 1
        # update square that has pieces based on the pieces lists
        for p in self.white_piece:
            row, col = p.location
            self.playing_board[row][col].set_piece(p)
        for p in self.black_piece:
            row, col = p.location
            self.playing_board[row][col].set_piece(p)

    def initialize_pieces(self):
        """ Fill the list of white and black pieces with Object Chesspieces in default position on board """
        # white pieces and their start positions
        color = 'W'
        wp_list = [('a1', 'R'), ('b1', 'N'), ('c1', 'B'), ('d1', 'Q'), ('e1', 'K'), ('f1', 'B'), ('g1', 'N'),
                   ('h1', 'R'),
                   ('a2', 'P'), ('b2', 'P'), ('c2', 'P'), ('d2', 'P'), ('e2', 'P'), ('f2', 'P'), ('g2', 'P'),
                   ('h2', 'P')]
        for loc, typ in wp_list:
            self.init_pieces_list(color, typ, loc)

        # Black pieces and their start positions
        color = 'B'
        bp_list = [('a8', 'R'), ('b8', 'N'), ('c8', 'B'), ('d8', 'Q'), ('e8', 'K'), ('f8', 'B'), ('g8', 'N'),
                   ('h8', 'R'),
                   ('a7', 'P'), ('b7', 'P'), ('c7', 'P'), ('d7', 'P'), ('e7', 'P'), ('f7', 'P'), ('g7', 'P'),
                   ('h7', 'P')]
        for loc, typ in bp_list:
            self.init_pieces_list(color, typ, loc)

    def move_piece(self, input):
        '''This method actually move the piece then update all objects related
        1 set new location on the chess piece object, also set piece_moved = True
        2 if new square already have a piece then remove that piece of the active piece list
        3 set new square to have the new piece
        4 set old square to clear the piece
        :param input String of the user input of a legal move
        '''

        # 1 if the move is Castling
        if '0' in input:
            self.move_piece_Catsle(input)

        # 2 if its any other legal moves
        else:
            # Translate the input to 2 coordination in tuple type
            oldLocation, newLocation = GameAssistant.texts_to_indexs(input)
            # Find the square object on these tuple locations
            new_squr = self.playing_board[newLocation[0]][newLocation[1]]
            old_squr = self.playing_board[oldLocation[0]][oldLocation[1]]
            # task 1 and 2
            old_squr.piece.moved = True
            old_squr.piece.location = newLocation
            if not new_squr.is_empty():
                self.remove_piece_from_list(new_squr.piece)
            # task 3 and 4
            new_squr.set_piece(old_squr.piece)
            old_squr.set_piece()

    def move_piece_Catsle(self, input):
        """helper function for move_piece, only execute castling move"""
        row = 0 if self.turn == 'W' else 7
        # 1 find the square that holds these pieces
        if input == '0 - 0':  # short castle
            old_king = (row, 4)
            new_king = (row, 6)
            old_rook = (row, 7)
            new_rook = (row, 5)
        else:  # Long castle
            old_king = (row, 4)
            new_king = (row, 2)
            old_rook = (row, 0)
            new_rook = (row, 3)
        old_king_squr = self.playing_board[old_king[0]][old_king[1]]
        old_rook_squr = self.playing_board[old_rook[0]][old_rook[1]]
        new_king_squr = self.playing_board[new_king[0]][new_king[1]]
        new_rook_squr = self.playing_board[new_rook[0]][new_rook[1]]

        # 2 update pieces with new location and assign move = True
        old_king_squr.piece.moved = True
        old_rook_squr.piece.moved = True
        old_king_squr.piece.location = new_king
        old_rook_squr.piece.location = new_rook

        # 3 set new squares to have new piece and clear old square of current piece
        new_king_squr.set_piece(old_king_squr.piece)
        new_rook_squr.set_piece(old_rook_squr.piece)
        old_king_squr.set_piece()
        old_rook_squr.set_piece()

    def change_turn(self):
        if Game.turn == 'W':
            Game.turn = 'B'
        else:
            Game.turn = 'W'

    def start_game(self):
        print("\nWhat's up bitch, lets play some chess eh?\n")
        while True:
            GameAssistant.update_valid_move_dict()
            valid_move_dict = self.valid_move_dict_W if self.turn == 'W' else self.valid_move_dict_B
            print(game)
            turn = "white's turn" if self.turn == 'W' else "black's turn"
            while True:
                user_inp = input(f"Its {turn}, whats your move my dude?\nType 'show' to show all legal moves.\n")
                if user_inp == 'show':
                    GameAssistant.print_valid_moves()
                    continue
                elif user_inp not in valid_move_dict:
                    print('Thats not a valid move bruh')
                    continue
                else: break
            self.move_piece(user_inp)
            self.change_turn()


class GameAssistant():
    '''Helper for class Game to do task non-gameplay-related'''

    @classmethod
    def print_valid_moves(cls):
        '''Print all the legal moves for User input'''
        queen, pawn, rook, bishop, knight, king = ['Queen: '], ['Pawn: '], ['Rook: '], ['Bishop: '], ['Knight: '], ['King: ']
        valid_move_dict = Game.valid_move_dict_W.keys() if Game.turn == 'W' else Game.valid_move_dict_B.keys()
        for move in valid_move_dict:
            if len(move) == 2 or move[0:2] == 'bx': pawn.append(move + ', ')
            elif move[0] == 'q': queen.append(move + ', ')
            elif move[0] == 'r': rook.append(move + ', ')
            elif move[0] == 'n': knight.append(move + ', ')
            elif move[0] == 'k': king.append(move + ', ')
            elif move[0] == 'b': bishop.append(move + ', ')
        pieces = [queen, pawn, rook, bishop, knight, king]
        for piece in pieces:
            if len(piece) > 1:
                result = ''
                for i, move in enumerate(piece):
                    if i%10 == 0: result += '\n     '
                    result += move
                result = result[:-2] + '.'
                print(result)

    @classmethod
    def index_to_text(cls, row, col):
        '''takes the index row and col of a position and translate it to equivalent square name
           on the chess board
           :return chess square name in lower case (f4, g2)'''
        col_dic = {0: 'a', 1: 'b', 2: 'c', 3: 'd', 4: 'e', 5: 'f', 6: 'g', 7: 'h'}
        return col_dic[col] + str(row + 1)

    @classmethod
    def text_to_index(cls, str):
        '''
        takes in ONE position a1 b1 c3 d5 then translate it to index in the board
        :return tuple, (row, column)
        '''
        str = str.lower()
        col_dic = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7}
        lst = list(str)
        return (int(lst[1]) - 1), col_dic[lst[0]]

    @classmethod
    def update_valid_move_dict(cls):
        '''Clear the dictionary of old valid moves and update with current valid moves'''
        if Game.turn == 'W':
            Game.valid_move_dict_W.clear()
            for p in ChessBoard.white_piece:
                for move in p.valid_move():
                    Game.valid_move_dict_W[move] = p
        else:
            Game.valid_move_dict_B.clear()
            for p in ChessBoard.black_piece:
                for move in p.valid_move():
                    Game.valid_move_dict_B[move] = p

    @classmethod
    def texts_to_indexs(cls, input):
        '''Translate a valid move (except Catsling) given by user input to 2 coordinations:
           one of the old square with the current piece and one of the target square
        :param input string of the legal move (user input)
        :return 2 tuples of locations of old square and new square (old square first)
        '''
        # Valid input examples: (Nfxd2, N3xd2, Bxc6), (e4), (Nf3), (Nfd2, N3d2)
        input = input.lower()
        new_coord = cls.text_to_index(input[-2::])
        if Game.turn == 'W':
            piece = Game.valid_move_dict_W[input]  # find the piece that can do this valid move
            old_coord = piece.location
        else:
            piece = Game.valid_move_dict_B[input]
            old_coord = piece.location

        return old_coord, new_coord


##########################################################################################

game = Game()
game.start_game()



# game start: loop of following sequence
# print, ask user, make a move, then change the turn,
# then update the list, print again as a cycle










