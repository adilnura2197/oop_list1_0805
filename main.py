class Patient:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def info(self):
        print(f"Bemor: {self.ism}, yoshi: {self.yosh}")


class Hospital:
    def __init__(self, nomi, bemorlar=[]):
        self.nomi = nomi
        self.bemorlar = bemorlar

    def bemor_qoshish(self, bemor):
        self.bemorlar.append(bemor)
        print(f"Yangi bemor ro'yxatga olindi: {bemor.ism}")

    def shifoxona_info(self):
        print(f"Shifoxona: {self.nomi}")

        for bemor in self.bemorlar:
            bemor.info()


p1 = Patient("Akbar", 35)
p2 = Patient("Zulfiya", 28)

roy = [p1, p2]

h1 = Hospital("Ibn Sino", roy)
h1.shifoxona_info()

p3 = Patient("Hamid", 40)
h1.bemor_qoshish(p3)
