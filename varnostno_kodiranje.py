from math import log2, ceil
import numpy as np

def izracunajCrc(vhod: list) -> str:
    crc = 0
    polinom = 0x9B  

    for bit in vhod:
        rem = (crc ^ ((int(bit) & 1) << 7)) & 0xFF
        if rem & 0x80:
            rem = ((rem << 1) & 0xFF) ^ polinom
        else:
            rem = (rem << 1) & 0xFF
        crc = rem

    crc_hex = format(crc, '02X')
    return crc_hex

def naloga3(vhod: list, n: int) -> tuple[list, str]:
    crc = 0
    m = ceil(log2(n))  
    k = n - m - 1      
    
    
    stDelov = len(vhod) // n
    izhod = []
    
    for i in range(stDelov):
        dio = vhod[i*n : (i+1)*n]

        y = np.array(dio[:-1], dtype=np.uint8)
        paritetniBit = dio[-1]                  

        
        H = []
        for j in range(1, n):
            binary = [int(b) for b in bin(j)[2:].zfill(m)]
            H.append(binary)
        H = np.array(H, dtype=np.uint8).T
        
        num_cols = H.shape[1]
        enaEnica = []
        ostalo = []

        for j in range(num_cols):
            col = H[:, j]
            if np.sum(col) == 1:
                enaEnica.append(j)
            else:
                ostalo.append(j)

    
        novo = ostalo + enaEnica[::-1]
        new_H = H[:, novo]


        s = np.mod(np.dot(new_H, y), 2)
        izracunanaPariteta = np.sum(y) % 2
       
        rezDela = y[:k].tolist()  
        
        if izracunanaPariteta == 0 and np.any(s):
            rezDela = [-1.0]*k
        
        
        elif np.all(s== 0):
            rezDela = y[:k].tolist()
        
        elif izracunanaPariteta == 1 and np.any(s):
            pozicijaNapake = np.where(np.all(new_H.T == s, axis=1))[0]
            if len(pozicijaNapake) > 0:
                y[pozicijaNapake[0]] ^= 1
                rezDela = y[:k].tolist()
        
        izhod.extend(rezDela)
    
    crc = izracunajCrc(vhod)
    return (izhod, crc)

