import tkinter as tk
from tkinter import messagebox

p1 = None
p2 = None
current_turn = None


window=tk.Tk()
window.title("Tic Tac Toe")
window.geometry("650x450")
window.resizable(False, False) 

info_frame= tk.Frame(window,background="#680707",width=200,height=450)
info_frame.grid(row=0,column=3,rowspan=3)
info_frame.grid_propagate(False)

title_lab= tk.Label(info_frame,text="TIC TAC TOE", fg="#CFCFCF",bg="#680707", padx=10,pady=10, font=("Georgia", 15,"bold"))
title_lab.grid(row=0, column=0, padx=20, pady=20)

p1_lab= tk.Label(info_frame,text="Enter player 1 name and symbol\n(seperated by ,)", bg="#CFCFCF",)
p1_lab.grid(row=1, column=0, padx=0, pady=20)
p1_ent=tk.Entry(info_frame, width=20)
p1_ent.grid(row=1, column=0, padx=10, pady=(70, 0))

p2_lab= tk.Label(info_frame,text="Enter player 2 name and symbol\n(seperated by ,)", bg="#CFCFCF", )
p2_lab.grid(row=2, column=0, padx=0, pady=60)
p2_ent=tk.Entry(info_frame, width=20)
p2_ent.grid(row=2, column=0, padx=10, pady=(70, 0))



def prt():

    global p1,p2, current_turn
    try:
        p1_name=((p1_ent.get()).split(","))[0]
        p1_symbol=((p1_ent.get()).split(","))[1].strip()

        p2_name=((p2_ent.get()).split(","))[0]
        p2_symbol=((p2_ent.get()).split(","))[1].strip()

        p1 = player(p1_name, symbol=p1_symbol)
        p2 = player(p2_name, symbol=p2_symbol)
        
        messagebox.showinfo("",f"Player {p1_name} has selected {p1_symbol} symbol \nPlayer {p2_name} has selected {p2_symbol} symbol")
        info_frame.destroy()
        window.geometry("450x450")

        current_turn=p1.symbol

    except (IndexError, AttributeError, ValueError):
        messagebox.showerror("Error","Enter a valid input to proceed.")  

start= tk.Button(info_frame,text= "Start",command=prt)
start.grid(row=3,column=0)

    

arr= [[1,2,3],[4,5,6],[7,8,9]]


class player:
    def __init__(self,name,move=None,symbol=None):
        self.name=name
        self.move = move
        self.symbol= symbol



def check_win(board,symbol):

    #checking wins for lines
    for i in range(3):

        #for rows
        if all(board[i][j] == symbol for j in range(3)):   
            return True
        
        #for columns
        if all(board[j][i] == symbol for j in range(3)):   
            return True


    #checking wins for diagonals
    if all(board[i][i] == symbol for i in range(3)):
        return True
    if all(board[i][2 - i] == symbol for i in range(3)):
        return True
    return False


def create_board():

    global arr, buttons

    buttons=[]
    for i in range(3):
        row=[]
        for j in range(3):
            frame = tk.Frame(window, width=150, height=150)
            frame.grid(row=i, column=j)
            frame.pack_propagate(False)  
            
            btn = tk.Button(frame, text=arr[i][j], font=("Arial", 50, "bold"),command=lambda r=i, c=j: on_click(r, c))
            btn.pack(fill="both", expand=True) 
            row.append(btn) 
        buttons.append(row) 

buttons = []
counter = 0

def on_click(row, col):
    global current_turn, counter

    if current_turn is None:  #game hasn't started yet
        return

    # place symbol
    arr[row][col] = current_turn
    buttons[row][col].config(text=current_turn, state="disabled",disabledforeground="#1B0ADE" if current_turn == p1.symbol else "#FF0000")
    counter += 1

    #check win
    if check_win(arr, current_turn):
        name = p1.name if current_turn == p1.symbol else p2.name
        messagebox.showinfo("Game Over", f"{name} wins!")
        disable_all()
        window.destroy()
        return

    #check draw
    if counter == 9:
        messagebox.showinfo("Game Over", "It's a draw!")
        disable_all()
        window.destroy()
        return

    #switch turn
    if current_turn == p1.symbol:
        current_turn = p2.symbol
    else:
        current_turn = p1.symbol

def disable_all():
    for row in buttons:
        for btn in row:
            btn.config(state="disabled")

create_board()


window.mainloop()