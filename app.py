from tkinter import *
from tkinter import filedialog, ttk

from PIL import Image, ImageFilter

root = Tk()
root.title("Procesador de Imágenes")
root.geometry("600x700")
root.configure(bg="#181825")

# Configurar estilos
style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#181825")
style.configure(
    "TLabel", background="#181825", foreground="#cdd6f4", font=("Arial", 10)
)
style.configure("Title.TLabel", font=("Arial", 14, "bold"), foreground="#cdd6f4")
style.configure("TButton", background="#cba6f7", font=("Arial", 10, "bold"), padding=10)
style.configure("TEntry", padding=5)

frm = ttk.Frame(root, padding=20)
frm.pack()

# Labels para mostrar la información
label_titulo = ttk.Label(frm, text="Información de la imagen:", style="Title.TLabel")
label_titulo.pack(pady=15)

label_formato = ttk.Label(frm, text="Formato: -")
label_formato.pack(pady=3)

label_tamaño = ttk.Label(frm, text="Tamaño: -")
label_tamaño.pack(pady=3)

label_width = ttk.Label(frm, text="Width: -")
label_width.pack(pady=3)

label_height = ttk.Label(frm, text="Height: -")
label_height.pack(pady=3)

label_filename = ttk.Label(frm, text="Nombre de archivo: -")
label_filename.pack(pady=3)

label_modo = ttk.Label(frm, text="Modo: -")
label_modo.pack(pady=3)


def process_image(img):
    i = img.filter(ImageFilter.CONTOUR)
    i.show()

    # Frame para guardar
    save_frame = ttk.Frame(frm)
    save_frame.pack(pady=15)

    ttk.Label(save_frame, text="Nombre de la imagen:").pack()
    entry = ttk.Entry(save_frame, width=30)
    entry.pack(pady=5)
    ttk.Button(
        save_frame, text="💾 Guardar", command=lambda: save(i, entry.get())
    ).pack(pady=10)


def save(img, name):
    if name:
        img.save(f"{name}.jpg")
        label_finish = ttk.Label(
            frm, text="✓ Imagen guardada correctamente", foreground="#a6e3a1"
        )
        label_finish.pack()


def load_image():
    img_path = filedialog.askopenfilename()
    if img_path:
        img = Image.open(img_path)

        # Actualizar información
        label_formato.config(text=f"Formato: {img.format}")
        label_tamaño.config(text=f"Tamaño: {img.size[0]} x {img.size[1]} px")
        label_width.config(text=f"Width: {img.width}")
        label_height.config(text=f"Height: {img.height}")
        label_filename.config(text=f"Nombre: {img.filename.split('/')[-1]}")
        label_modo.config(text=f"Modo: {img.mode}")

        label_msg = ttk.Label(
            frm, text="✓ Imagen cargada correctamente", foreground="#a6e3a1"
        )
        label_msg.pack(pady=10)

        ttk.Button(
            frm, text="🎨 Convertir a Dibujo", command=lambda: process_image(img)
        ).pack(pady=10)


ttk.Button(frm, text="📁 Cargar imagen", command=load_image).pack(pady=20)

root.mainloop()
