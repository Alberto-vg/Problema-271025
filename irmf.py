import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np

# PARÁMETROS
nii_file = 'sub-01_task-rest_bold.nii.gz'

# Dimensiones conocidas del archivo
sx = 64
sy = 64
sz = 36
st = 180

# Cortes que mostrar 
x_sel = 32   # sagital (antes era 10)
y_sel = 32   # coronal (antes era 20)
z_sel = 18   # axial  (antes era 20)
t_sel = 179  # volumen temporal

# CARGA Y EXTRACCIÓN
img = nib.load(nii_file)
data = img.get_fdata()

# Tomar el volumen en t_sel
vol = data[:, :, :, t_sel]  # (sx, sy, sz)

# CORTES
sagital = vol[x_sel, :, :]    # (sy, sz)
coronal = vol[:, y_sel, :]    # (sx, sz)
axial = vol[:, :, z_sel]      # (sx, sy)

# Rotar para visualización
sagital_rot = np.rot90(sagital)
coronal_rot = np.rot90(coronal)
axial_rot = np.rot90(axial)

# Tamaños
sag_h = sagital_rot.shape[0]
sag_w = sagital_rot.shape[1]

cor_h = coronal_rot.shape[0]
cor_w = coronal_rot.shape[1]

ax_h = axial_rot.shape[0]
ax_w = axial_rot.shape[1]

alto_fila_superior = sag_h
if cor_h > alto_fila_superior:
    alto_fila_superior = cor_h

alto_fila_inferior = ax_h
alto_total = alto_fila_superior + alto_fila_inferior

ancho_col_izq = sag_w
if ax_w > ancho_col_izq:
    ancho_col_izq = ax_w

ancho_col_der = cor_w
ancho_total = ancho_col_izq + ancho_col_der

final_img = np.zeros((alto_total, ancho_total))

# Pegar sagital (arriba izq)
final_img[0:sag_h, 0:sag_w] = sagital_rot

# Pegar coronal (arriba der)
inicio_col_coronal = ancho_col_izq
final_img[0:cor_h, inicio_col_coronal:inicio_col_coronal+cor_w] = coronal_rot

# Pegar axial (abajo izq)
inicio_fila_axial = alto_fila_superior
final_img[inicio_fila_axial:inicio_fila_axial+ax_h, 0:ax_w] = axial_rot

plt.imshow(final_img, cmap='gray')
plt.title("Sagital (arriba izq) | Coronal (arriba der) | Axial (abajo izq)")
plt.axis('off')
plt.show()


