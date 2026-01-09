from math import log2
from collections import Counter

def naloga2(znacilke: dict, razredi: list, koraki: int) -> tuple:
    n = len(razredi)
    
    uporabljeneZnacilke = []
    grupe = [list(range(n))]

    for _ in range(koraki):
        najZnacilka = None
        najNovaGrupe = None
        minPovpEntropija = float('inf')

        for znacilka in znacilke:
            if znacilka in uporabljeneZnacilke:
                continue

            noveGrupe = []
            for grupa in grupe:
                razdeli = {}
                for i in grupa: 
                    vrednost = znacilke[znacilka][i]
                    if vrednost not in razdeli:
                        razdeli[vrednost] = []
                    razdeli[vrednost].append(i)
                noveGrupe.extend(razdeli.values())

            ukupnoEl = sum(len(g) for g in noveGrupe)
            povpEntropija = 0.0
            for g in noveGrupe:
                counts = Counter(razredi[i] for i in g)
                entropijaGrupe = 0.0
                stElVGrupi = len(g)
                if stElVGrupi == 0:
                    continue
                for count in counts.values():
                    p = count / stElVGrupi
                    entropijaGrupe -= p * log2(p) 
                povpEntropija += (stElVGrupi / ukupnoEl) * entropijaGrupe

            if povpEntropija < minPovpEntropija:
                minPovpEntropija = povpEntropija
                najNovaGrupe = noveGrupe
                najZnacilka = znacilka
        
        if najZnacilka is None:
            break

        uporabljeneZnacilke.append(najZnacilka)
        grupe = najNovaGrupe

    
    ukupnoEl = sum(len(g) for g in grupe)
    koncnaEntropija = 0.0
    for g in grupe:
        counts = Counter(razredi[i] for i in g)
        entropijaGrupe = 0.0
        stElVGrupi = len(g)
        if stElVGrupi == 0:
             continue
        for count in counts.values():
            p = count / stElVGrupi
            entropijaGrupe -= p * log2(p)
        koncnaEntropija += (stElVGrupi / ukupnoEl) * entropijaGrupe

    tacno = 0
    for grupa in grupe:
        if not grupa:
            continue
        najPogostejsiRazred = Counter(razredi[i] for i in grupa).most_common(1)[0][0]
        tacno += sum(1 for i in grupa if razredi[i] == najPogostejsiRazred)

    tacnost = tacno / n

    return (koncnaEntropija, tacnost)