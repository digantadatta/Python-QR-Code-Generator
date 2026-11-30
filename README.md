# Python QR Code Generator

Two small Python scripts that generate QR code images (PNG) using the [`qrcode`](https://pypi.org/project/qrcode/) library.

| Script | What it does | Default output |
|--------|--------------|----------------|
| `qr_code_generator.py` | Basic black-and-white QR code | `Google_Link_Code.png` |
| `Decorative_qrcode_file.py` | Coloured QR code (cyan on black by default) with high error correction | `GoogleSiteQR.png` |

## Sample output

`GoogleSiteQR.png` is the output of `Decorative_qrcode_file.py` with its defaults (it encodes `http://www.google.com/`):

![Decorative QR code](GoogleSiteQR.png)

`Google_Link_Code.png` is a sample QR image kept in the repository. Running `qr_code_generator.py` with no arguments writes a file with this name, overwriting it with a QR code for the sample text in the script.

## Features

- Generate a QR code from any text or URL
- Choose the output file name
- Decorative script: choose the module (fill) and background colours; uses error correction level H (highest) and a fixed box size of 10 pixels and border of 4
- Both scripts work with no arguments and keep their original default output
- Empty input is rejected with a clear error message

## Tech stack

- Python 3
- [qrcode](https://pypi.org/project/qrcode/) with [Pillow](https://pypi.org/project/pillow/) (installed through the `qrcode[pil]` extra)

## Setup

```bash
git clone https://github.com/digantadatta/Python-QR-Code-Generator.git
cd Python-QR-Code-Generator

python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
# Defaults (same output as before)
python qr_code_generator.py
python Decorative_qrcode_file.py

# Custom text and output file
python qr_code_generator.py "Hello, world" -o hello.png

# Custom URL and colours
python Decorative_qrcode_file.py https://example.com -o example.png --fill-color red --back-color white
```

Run either script with `-h` to see all options.

## Use from Python

```python
from qr_code_generator import generate_qr
from Decorative_qrcode_file import generate_decorative_qr

generate_qr("Hello, world", "hello.png")
generate_decorative_qr("https://example.com", "example.png", fill_color="red", back_color="white")
```

## Project structure

```
.
├── qr_code_generator.py        # Basic QR code generator
├── Decorative_qrcode_file.py   # Coloured QR code generator
├── GoogleSiteQR.png            # Sample output
├── Google_Link_Code.png        # Sample output
├── requirements.txt
├── .github/workflows/ci.yml    # CI: compile, flake8, smoke test
└── LICENSE
```

## More about the qrcode library

The earlier version of this README was a copy of the documentation of the `qrcode` library. That documentation (SVG output, styled images, console output and more) is available at https://github.com/lincolnloop/python-qrcode .

## License

Released under the [MIT License](LICENSE).
