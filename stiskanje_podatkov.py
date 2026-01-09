from collections import Counter 

def naloga1(vhod: list, vhodS: list) -> tuple[list, list, float]:
  """
  Izvedemo kodiranje ali dekodiranje z algoritmom BPE. 
  Najvecja dolzina vhodS je 4096.

  Parameters
  ----------
  vhod : list
    Seznam vhodnih znakov: bodisi znaki abecede (ASCII)
    (ko kodiramo) bodisi indeksi 
    (ko dekodiramo).
  vhodS : list 
    Seznam ASCII kod in parov indeksov 
    ce je []: kodiramo vhod
    sicer: dekodiramo vhod

  Returns
  -------
  (izhod, izhodS, R) : tuple[list, list, float]
      izhod : list
          Ce kodiramo: "izhod" je kodiran "vhod", 
          Ce dekodiramo: "izhod" je dekodiran "vhod"
      izhodS : list
          Ce kodiramo: seznam ASCII kod in parov indeksov
          Ce dekodiramo: []
      R : float
          Kompresijsko razmerje
  """
  izhodS = []
  izhod = []
  R = 0
 
 
  if vhodS == []:
      for i in range(256):
        izhodS.append(i)

      izhod = [ord(znak) if isinstance(znak, str) else znak for znak in vhod]

      while(len(izhodS) < 4096):
      
        pari = [(izhod[i], izhod[i + 1]) for i in range(len(izhod)- 1)]
        pariCount = Counter(pari); 
    
        frekvenca = max(pariCount.values())

        najcesci = max(pariCount, key=pariCount.get)

        if frekvenca < 2:
          break

        ix = len(izhodS)
        izhodS.append(najcesci)

        noviV = []
        i = 0
        while(i < len(izhod)):

          if(i < len(izhod) -1 and (izhod[i], izhod[i + 1]) == najcesci):
              noviV.append(ix)
              i += 2
          else:
              noviV.append(izhod[i])
              i += 1

        izhod = noviV
  
      R = (8 * len(vhod))/(12 * len(izhod))
  else:
      i = len(vhodS) -1

      vhod1 = vhod

      while i >= 256:
          vhod1 = [v for x in vhod1 for v in (vhodS[i] if x == i else (x,))]
          i -= 1


      izhod = [chr(x) for x in vhod1]
      R = (8 * len(izhod))/(12 * len(vhod))

  return (izhod, izhodS, R)

#vhod = ['a', 'b', ' ', 'b', 'a', 'b', 'a', 'a', ' ', 'a', 'b', 'a', 'a', 'a']
#vhod = [256, 32, 98, 258, 32, 258, 97]
#vhodS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 
        #55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 
        #107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 
        #150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 
        #193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 
        #236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, (97, 98), (97, 97), (256, 257)]
#vhodS = []  
#izhod, slovar, R = naloga1(vhod, vhodS)

#print(izhod)
#print(slovar)
#print(R)
#print(len(vhod))
#print(len(izhod))
