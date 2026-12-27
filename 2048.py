import random as r

class Board:
    def __init__(self):
        self.count=0
        self.free_col=[]
        self.map=[]
        self.map_old=[]
    def build_map(self,board_size):
        self.map=[[0] * board_size for _ in range(board_size)]


    def find_free_col(self):
        self.free_col = []
        for row_index, row in enumerate(self.map):
            for col_index, col in enumerate(row):
                if not col:
                    self.free_col.append((row_index, col_index))
    def spawn(self):
        self.find_free_col()
        num = r.choice(self.free_col)
        self.free_col.remove(num)
        self.map[num[0]][num[1]] = r.choice([2, 2, 2, 2,2,2,2,2,2, 4])
    def have_won(self):
        win=False
        for row in self.map:
            if 2048 in row:
                win=True
                break
        return win
    def reset(self, board_size):
        self.count = 0
        self.map_old = []
        self.free_col = []
        self.build_map(board_size)
        for _ in range(2):
            self.spawn()


    def game_over(self):
        status = True
        self.find_free_col()
        if  self.free_col:
            status=False
        map = [row[:] for row in self.map]

        for row_index in range(len(map)):
            for col in range(len(map)-1):
                if map[row_index][col] == map[row_index][col + 1]:
                    status = False
        for row_index in range(len(map)-1):
            for col  in range(len(map)):
                if map[row_index][col] == map[row_index + 1][col]:
                    status = False
        return status
    def collation(self):
        if self.map_old!=self.map:
            changes=True
        else:
            changes=False
        return changes

    def connection(self,row):
        row_size=len(row)-1
        steps=0
        while steps<row_size :
            if row[steps]==row[steps+1]:
                row[steps]*=2
                self.count+=row[steps]
                row.pop(steps+1)
                row_size-=1
                steps+=1
            else:
                steps+=1
        return row

    def move_right(self):
        self.map_old = [row[:] for row in self.map]
        for row_index,row in enumerate(self.map):
            row_size=len(row)
            row=[x for x in row if x != 0]
            row=row[::-1]
            row=self.connection(row)
            row=row[::-1]
            for _ in range(row_size-len(row)):
                row.insert(0,0)
            self.map[row_index]=row
        return self.collation()

    def move_left(self):
        self.map_old = [row[:] for row in self.map]
        for row_index,row in enumerate(self.map):
            row_size=len(row)
            row=[x for x in row if x != 0]
            row=self.connection(row)
            for _ in range(row_size-len(row)):
                row.append(0)
            self.map[row_index]=row
        return self.collation()
    def move_up(self):
        self.map_old = [row[:] for row in self.map]
        num_list=[]
        for row_index,row in enumerate(self.map):
            for col_index,col in enumerate(row):
                num_list.append(self.map[col_index][row_index])
            num_list_size=len(num_list)
            num_list=[x for x in num_list if x!=0]
            num_list=self.connection(num_list)
            for _ in range(num_list_size-len(num_list)):
                num_list.append(0)
            for num_index,num in enumerate(num_list):
                self.map[num_index][row_index]=num
            num_list=[]
        return self.collation()
    def move_down(self):
        self.map_old = [row[:] for row in self.map]
        num_list=[]
        for row_index,row in enumerate(self.map):
            for col_index,col in enumerate(row):
                num_list.append(self.map[col_index][row_index])
            num_list_size=len(num_list)
            num_list=[x for x in num_list if x!=0]
            num_list=num_list[::-1]
            num_list=self.connection(num_list)
            num_list=num_list[::-1]
            for _ in range(num_list_size-len(num_list)):
                num_list.insert(0,0)
            for num_index,num in enumerate(num_list):
                self.map[num_index][row_index]=num
            num_list=[]
        return self.collation()
def print_map(map):
    for row in range(len(map)):
        print(map[row])
board=Board()
board_s=0
login=False
while not login:
    try:
        board_s=int(input("Enter board size: "))

    except ValueError:
        print("Invalid board size")
    else:
        if board_s<=2:
            print("Invalid board size")
        else:
            login=True
            board.build_map(board_s)
            for _ in range(2):
                board.spawn()

while True:
    print_map(board.map)
    print(f' count: {board.count}')
    try:
        action = int(input('''Enter move: 
            1: right
            2: left
            3: up
            4: down
            5: exit
    '''))
    except ValueError:
        print("Invalid move")
        continue

    if action == 5:
        break
    elif action == 1:
        changed = board.move_right()
    elif action == 2:
        changed = board.move_left()
    elif action == 3:
        changed = board.move_up()
    elif action == 4:
        changed = board.move_down()
    else:
        print("Invalid move")
        continue

    if changed:
        board.spawn()

    if board.have_won():
        print("You won!")
        break

    if board.game_over():
        print("Game over!")
        try:
            choice = int(input("1: new game\n2: exit\n"))
        except ValueError:
            choice = 2
        if choice == 1:
            board.reset(board_s)
            continue
        else:
            break








