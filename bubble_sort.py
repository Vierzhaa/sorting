import os

angka_random=[]
def cls():
    os.system('cls' if os.name == 'nt' else 'clear')
def sort(angka):
    tanda=[]
    p=len(angka)
    for j in range(p):
        tanda.append(1)   
    for i in range(p):
        ganti=False
        for l in range(p-i-1):
            if angka[l] > angka[l+1]:
                        
                angka[l],angka[l+1]=angka[l+1],angka[l]
                ganti=True
                if ganti:
                    for m in range(p):
                        tanda[m]=1
                        t,tt=l,l+1
                    if t+2 <= len(angka)-1:
                        tanda[t+2],tanda[tt]="<",">"
                
                print(l,angka)
                print("-",tanda)
                
        if not ganti:
            return angka
            break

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
