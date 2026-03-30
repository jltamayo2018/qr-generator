import argparse
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import qrcode


OUTPUT_DIR = Path("qrs")


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"
    return url


def is_valid_url(url: str) -> bool:
    parsed = urlparse(url)
    return bool(parsed.scheme and parsed.netloc)


def safe_filename_from_url(url: str) -> str:
    parsed = urlparse(url)
    base = f"{parsed.netloc}{parsed.path}".strip("/")

    if not base:
        base = parsed.netloc or "qr"

    base = base.replace("/", "_")
    base = re.sub(r"[^a-zA-Z0-9._-]", "_", base)
    base = re.sub(r"_+", "_", base).strip("_")

    if not base:
        base = "qr"

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base}_{timestamp}.png"


def generate_qr(url: str, output_path: Path) -> Path:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path)

    return output_path.resolve()


def main():
    parser = argparse.ArgumentParser(
        description="Genera un código QR en PNG a partir de una URL."
    )
    parser.add_argument(
        "url",
        help="URL a convertir en QR. Ejemplo: https://github.com/jltamayo2018",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Nombre opcional del archivo de salida. Se guardará dentro de la carpeta qrs.",
    )

    args = parser.parse_args()

    url = normalize_url(args.url)

    if not is_valid_url(url):
        print("Error: la URL no es válida.")
        raise SystemExit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    filename = args.output if args.output else safe_filename_from_url(url)
    if not filename.lower().endswith(".png"):
        filename += ".png"

    output_path = OUTPUT_DIR / filename
    saved_path = generate_qr(url, output_path)

    print(f"QR generado correctamente: {saved_path}")


if __name__ == "__main__":
    main()