# 🎨 Procesador de Imágenes

Una aplicación de escritorio simple desarrollada en Python que convierte imágenes en dibujos utilizando filtros de procesamiento de imágenes.

## 📋 Descripción

Este programa permite cargar una imagen, visualizar sus características técnicas y aplicarle un filtro de contorno para darle apariencia de dibujo. Además, permite guardar el resultado procesado.

## ✨ Características

- 📁 Carga de imágenes desde el explorador de archivos
- 📊 Visualización de información de la imagen:
  - Formato (JPEG, PNG, etc.)
  - Dimensiones (ancho x alto)
  - Modo de color (RGB, RGBA, etc.)
  - Nombre del archivo
- 🖼️ Conversión de imagen a dibujo con filtro CONTOUR
- 💾 Guardado de la imagen procesada

## 🛠️ Tecnologías utilizadas

- **Python 3.x**
- **Tkinter** - Interfaz gráfica
- **Pillow (PIL)** - Procesamiento de imágenes

## 📦 Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/tu-usuario/procesador-imagenes.git
cd procesador-imagenes
```

2. Instala las dependencias:
```bash
pip install pillow
```

## 🚀 Uso

Ejecuta el programa:
```bash
python main.py
```

### Pasos:
1. Haz clic en "📁 Cargar imagen"
2. Selecciona una imagen de tu computadora
3. Visualiza la información de la imagen
4. Haz clic en "🎨 Convertir a Dibujo"
5. Ingresa un nombre para guardar la imagen procesada
6. Haz clic en "💾 Guardar"

## 📸 Captura de pantalla

![Captura de pantalla](screenshot.png)

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar el proyecto:

1. Fork el proyecto
2. Crea una rama para tu característica (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## 👨‍💻 Autor

Tu Nombre - [Tu GitHub](https://github.com/tu-usuario)

## 🙏 Agradecimientos

- Proyecto desarrollado como práctica de aprendizaje de Python
- Gracias a la comunidad de Python y Pillow por la documentación
```

## 📌 Consejos adicionales:

1. **Agrega una captura de pantalla**: Toma un screenshot de tu aplicación y guárdalo como `screenshot.png` en la raíz del proyecto

2. **Crea un archivo `.gitignore`**:
```
__pycache__/
*.pyc
*.jpg
*.png
*.jpeg
venv/
```

3. **Opcional - Agrega un `requirements.txt`**:
```
Pillow==10.1.0
