from tkinter import *

currentPlayer = "X"
moves = 0

def selectedSquare(btn):
    global moves, currentPlayer
    moves += 1
    if currentPlayer == "X": 
        btn.config(text="X")
        btn.config(state=DISABLED)
        currentPlayer = "0"
    elif currentPlayer == "0":
        btn.config(text="0")
        btn.config(state=DISABLED)
        currentPlayer = "X"
    checkWinner()

def checkWinner():
    b1 = btn1.cget('text')
    b2 = btn2.cget('text')
    b3 = btn3.cget('text')
    b4 = btn4.cget('text')
    b5 = btn5.cget('text')
    b6 = btn6.cget('text')
    b7 = btn7.cget('text')
    b8 = btn8.cget('text')
    b9 = btn9.cget('text')
    if (b1 == "X" and b2 == "X" and b3 == "X") or (b4 == "X" and b5 == "X" and b6 == "X") or (b7 == "X" and b8 == "X" and b9 == "X") or (b1 == "X" and b4 == "X" and b7 == "X") or (b2 == "X" and b5 == "X" and b8 == "X") or (b3 == "X" and b6 == "X" and b9 == "X") or (b1 == "X" and b5 == "X" and b9 == "X") or (b3 == "X" and b5 == "X" and b7 == "X"): l1.config(text="X wins")
    elif (b1 == "0" and b2 == "0" and b3 == "0") or (b4 == "0" and b5 == "0" and b6 == "0") or (b7 == "0" and b8 == "0" and b9 == "0") or (b1 == "0" and b4 == "0" and b7 == "0") or (b2 == "0" and b5 == "0" and b8 == "0") or (b3 == "0" and b6 == "0" and b9 == "0") or (b1 == "0" and b5 == "0" and b9 == "0") or (b3 == "0" and b5 == "0" and b7 == "0"): l1.config(text="0 wins")
    elif moves == 9: l1.config(text="Tie")


win = Tk()
win.geometry('300x400')
btn1 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn1),width=5,height=3)
btn1.grid(row=2, column=1)

btn2 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn2),width=5,height=3)
btn2.grid(row=2, column=2)

btn3 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn3),width=5,height=3)
btn3.grid(row=2, column=3)

btn4 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn4),width=5,height=3)
btn4.grid(row=3, column=1)

btn5 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn5),width=5,height=3)
btn5.grid(row=3, column=2)

btn6 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn6),width=5,height=3)
btn6.grid(row=3, column=3)

btn7 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn7),width=5,height=3)
btn7.grid(row=4, column=1)

btn8 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn8),width=5,height=3)
btn8.grid(row=4, column=2)

btn9 = Button(win, text="", font=('arial', 20), command=lambda: selectedSquare(btn9),width=5,height=3)
btn9.grid(row=4, column=3)

l1 = Label(win,text="")
l1.grid(row=5, column=1, columnspan=3)



win.mainloop()