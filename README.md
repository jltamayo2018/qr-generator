# QR Generator

💡 Genera códigos QR desde la terminal de forma rápida.

Mini programa que genera una imagen QR en formato PNG a partir de una URL.

## Qué hace

- Recibe una URL por terminal
- Genera un código QR
- Guarda la imagen dentro de la carpeta `qrs/`

## 🚀 Uso rápido con ejecutable en Windows (sin instalar nada)

Descarga `qr-generator.exe` desde la sección **Releases** y ejecútalo desde terminal:

```powershell
.\qr-generator.exe https://github.com/jltamayo2018
```

También puedes usar una URL sin `https://`:

```powershell
.\qr-generator.exe github.com/jltamayo2018
```

📁 El archivo PNG se guardará automáticamente dentro de la carpeta `qrs/`.

## ✏️ Nombre personalizado del archivo

```powershell
.\qr-generator.exe https://github.com/jltamayo2018 -o mi_qr.png
```

## 🧑‍💻 Uso con Python (modo desarrollo)

Si quieres modificar el código y no utilizar el ejecutable:

```powershell
python -m pip install -r requirements.txt
python main.py https://github.com/jltamayo2018
```

## 📦 Estructura del proyecto

```text
qr-generator/
├─ main.py
├─ requirements.txt
├─ README.md
├─ qrs/
└─ dist/
   └─ qr-generator.exe
```

## 📌 Notas

- No necesitas instalar Python para usar el `.exe`
- El archivo es compatible con Windows
- Para otros sistemas (Mac/Linux) habría que generar otro ejecutable