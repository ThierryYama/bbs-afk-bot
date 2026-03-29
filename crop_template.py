import sys
import cv2

img_path = sys.argv[1]
out_path = sys.argv[2]

img = cv2.imread(img_path)
print(f"Resolução: {img.shape[1]}x{img.shape[0]}")
print("Selecione a região do botão na janela que vai abrir.")
print("Aperte ENTER ou ESPAÇO para confirmar, C para cancelar.")

roi = cv2.selectROI("Selecione o botao", img, fromCenter=False)
cv2.destroyAllWindows()

x, y, w, h = roi
crop = img[y:y+h, x:x+w]
cv2.imwrite(out_path, crop)
print(f"Salvo em: {out_path}")
