import tkinter as tk
from bj_modul import bj_jatekos, palya, jatekos

def indit_labirintus():
    m = palya()
    jm = jatekos()
    ablak = tk.Tk()
    ablak.title("BJ Labirintus")
    vaszon = tk.Canvas(ablak, width=m, height=m, bg="white")
    vaszon.pack()
    falak = [
        (0, 100, 300, 120),
        (100, 200, 400, 220),
        (0, 300, 300, 320)
    ]

    for x1, y1, x2, y2 in falak:
        vaszon.create_rectangle(x1, y1, x2, y2, fill="black")
    cel = vaszon.create_rectangle(m - 40, m - 40, m - 10, m - 10, fill="purple")
    j = bj_jatekos(20, 20)
    j_id = vaszon.create_rectangle(j.x, j.y, j.x + jm, j.y + jm, fill=j.szin)

    def utkozes(nx, ny):
        for x1, y1, x2, y2 in falak:
            if nx < x2 and nx + jm > x1 and ny < y2 and ny + jm > y1:
                return True
        return False

    def billentyu(event):
        dx = dy = 0
        if event.keysym == "Up":
            dy = -10
        elif event.keysym == "Down":
            dy = 10
        elif event.keysym == "Left":
            dx = -10
        elif event.keysym == "Right":
            dx = 10
        nx = j.x + dx
        ny = j.y + dy

        if not utkozes(nx, ny):
            j.mozog(dx, dy)
            vaszon.coords(j_id, j.x, j.y, j.x + jm, j.y + jm)
        cx1, cy1, cx2, cy2 = vaszon.coords(cel)
        if j.x > cx1 and j.x < cx2 and j.y > cy1 and j.y < cy2:
            vaszon.create_text(200, 200, text="Nyertél!!", font=("Arial", 24), fill="pink")

    ablak.bind("<KeyPress>", billentyu)
    ablak.mainloop()
