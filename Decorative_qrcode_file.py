"""Generate a coloured QR code (cyan on black by default) and save it as a PNG.

With no arguments this behaves as before: it encodes ``http://www.google.com/``
and writes ``GoogleSiteQR.png``. Requires Pillow (installed via ``qrcode[pil]``).
"""
import argparse

import qrcode

DEFAULT_DATA = "http://www.google.com/"
DEFAULT_OUTPUT = "GoogleSiteQR.png"


def generate_decorative_qr(data, output=DEFAULT_OUTPUT, fill_color="cyan", back_color="black"):
    """Encode ``data`` as a high error-correction QR code in the given colours."""
    if not data:
        raise ValueError("data must not be empty")
    qr = qrcode.QRCode(version=1,
                       error_correction=qrcode.constants.ERROR_CORRECT_H,
                       box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(output)
    return output


def main(argv=None):
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description="Generate a coloured QR code PNG.")
    parser.add_argument("data", nargs="?", default=DEFAULT_DATA,
                        help="text or URL to encode (default: %(default)s)")
    parser.add_argument("-o", "--output", default=DEFAULT_OUTPUT,
                        help="output image file (default: %(default)s)")
    parser.add_argument("--fill-color", default="cyan",
                        help="colour of the QR modules (default: %(default)s)")
    parser.add_argument("--back-color", default="black",
                        help="background colour (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        path = generate_decorative_qr(args.data, args.output, args.fill_color, args.back_color)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Saved QR code to {path}")


if __name__ == "__main__":
    main()
