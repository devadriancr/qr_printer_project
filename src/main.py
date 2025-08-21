"""
Main application to print ULID QR codes on Honeywell Intermec PM43 printer.
"""
import sys
import os

# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from printer.zpl_generator import ZPLGenerator
from printer.honeywell_printer import HoneywellPrinter

def print_ulid_qr(ulid):
    """
    Generate and print a QR code for the given ULID.

    Args:
        ulid (str): The ULID to print

    Returns:
        bool: True if successful, False otherwise
    """
    if len(ulid) != 26:
        print(f"Error: Invalid ULID length. Expected 26 characters, got {len(ulid)}")
        return False

    zpl_gen = ZPLGenerator()
    # QR más grande posible (module_size=10) y sin texto
    zpl_code = zpl_gen.generate_label(ulid, module_size=10, include_text=False)

    printer = HoneywellPrinter()
    success = printer.send_to_printer(zpl_code)

    if success:
        print(f"Successfully printed ULID: {ulid}")
    else:
        print(f"Failed to print ULID: {ulid}")

    return success

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) != 2:
        print("Usage: python main.py <ULID>")
        print("Example: python main.py 01K34A7B43ASCMQ3RPXMDT34K1")
        sys.exit(1)

    ulid = sys.argv[1]
    success = print_ulid_qr(ulid)

    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
