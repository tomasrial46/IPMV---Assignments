import cv2
from IPython.display import Image, display

def cv2_imshow(a):
    # Recorta a 0-255 y pasa a uint8 (la celda 29 genera una imagen en float)
    a = a.clip(0, 255).astype('uint8')
    # Codifica la imagen BGR como PNG (imencode ya espera BGR)
    ok, buf = cv2.imencode('.png', a)
    # Muestra el PNG como salida de la celda
    display(Image(data=buf.tobytes()))