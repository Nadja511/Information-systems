import numpy as np

def naloga41(slika: np.array, prag: float) -> float:
    N, M = slika.shape

    # 1. DFT
    F = np.fft.fft2(slika)

    # 2. Premik (0,0) v središče
    F_shifted = np.fft.fftshift(F)

    # 3. Filter (visokoprepustni)
    y, x = np.ogrid[:N, :M]
    cy, cx = N // 2, M // 2
    norm_y = (y - cy) / N
    norm_x = (x - cx) / M
    H = ((norm_y**2 + norm_x**2) >= prag**2).astype(float)

    # 4. Filtriranje
    F_filtered = F_shifted * H

    # 5. Obraten premik
    F_back = np.fft.ifftshift(F_filtered)

    # 6. Inverzna DFT
    slika_obdelana = np.fft.ifft2(F_back)

    # 7. Realni del in omejitev
    slika_obdelana = np.real(slika_obdelana)
    slika_obdelana = np.clip(slika_obdelana, 0, 1)

    # 8. Medsebojna informacija
    G = 256
    hist_vhod, _ = np.histogram(slika, bins=G, range=(0,1), density=False)
    hist_obdelana, _ = np.histogram(slika_obdelana, bins=G, range=(0,1), density=False)
    hist2d, _, _ = np.histogram2d(slika.ravel(), slika_obdelana.ravel(), bins=G, range=[[0,1],[0,1]])

    pv = hist_vhod / hist_vhod.sum()
    po = hist_obdelana / hist_obdelana.sum()
    pvo = hist2d / hist2d.sum()

    H_v = -np.sum(pv[pv > 0] * np.log2(pv[pv > 0]))
    H_o = -np.sum(po[po > 0] * np.log2(po[po > 0]))
    H_vo = -np.sum(pvo[pvo > 0] * np.log2(pvo[pvo > 0]))

    MI = H_v + H_o - H_vo
    return MI