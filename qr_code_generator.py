"""Generate a basic black-and-white QR code and save it as a PNG image.

With no arguments this behaves as before: it encodes a sample text and writes
``Google_Link_Code.png``. Pass your own text and output file to customise it.
"""
import argparse

import qrcode

DEFAULT_DATA = "This is a test image and will be displayed as QRCode"
DEFAULT_OUTPUT = "Google_Link_Code.png"


def generate_qr(data, output=DEFAULT_OUTPUT):
    """Encode ``data`` as a QR code and save the image to ``output``."""
    if not data:
        raise ValueError("data must not be empty")
    img = qrcode.make(data)
    img.save(output)
    return output


def main(argv=None):
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description="Generate a QR code PNG.")
    parser.add_argument("data", nargs="?", default=DEFAULT_DATA,
                        help="text or URL to encode (default: a sample sentence)")
    parser.add_argument("-o", "--output", default=DEFAULT_OUTPUT,
                        help="output image file (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        path = generate_qr(args.data, args.output)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Saved QR code to {path}")


if __name__ == "__main__":
    main()
