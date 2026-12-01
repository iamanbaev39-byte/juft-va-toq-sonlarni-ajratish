class Raqam_tahlil:
    def __init__(self, son: int):
        self.son = str(abs(son))

    def hisobla(self) -> dict:
        juft = sum(1 for belgi in self.son if int(belgi) % 2 == 0)
        toq = len(self.son) - juft
        return {"juft": juft, "toq": toq}


tahlil = Raqam_tahlil(int(input("Son kiriting: ")))
natija = tahlil.hisobla()
print(f"Juft raqamlar: {natija['juft']} ta, Toq raqamlar: {natija['toq']} ta")