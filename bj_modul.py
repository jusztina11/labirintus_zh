def szin():
    return "pink"

def palya():
    return 400

def jatekos():
    return 20

class bj_jatekos:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.szin = szin()

    def mozog(self, dx, dy):
        self.x += dx
        self.y += dy

    def poz(self):
        return self.x, self.y
