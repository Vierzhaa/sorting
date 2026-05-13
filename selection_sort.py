import os

angka_random=[]
def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def sort(angka):
    pj=len(angka)
    for i in range(pj):
        print(i,angka)
        idx_tr=i
        for j in range(i+1,pj):
            if  angka[idx_tr] > angka[j]:
                idx_tr=j
        angka[i],angka[idx_tr]=angka[idx_tr],angka[i]
    return angka

while True:
    print(angka_random)
    angka=input("angka random (enter untuk berhenti) : ")
    if angka == '':
        break
    try:
        angka_random.append(int(angka))
        cls()
    except ValueError:
        print("harus angka dong")
        input("ulang : ")
        cls()

sort(angka_random)