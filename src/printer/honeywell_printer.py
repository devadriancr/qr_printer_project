"""
Interface for Honeywell Intermec PM43 printer.
"""
import win32print

class HoneywellPrinter:
    def __init__(self, printer_name="Intermec PM43 (203 dpi)"):
        self.printer_name = printer_name

    def send_to_printer(self, zpl_data):
        """
        Send ZPL data to the printer.

        Args:
            zpl_data (str): ZPL code to print

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            hprinter = win32print.OpenPrinter(self.printer_name)

            # Reset/Config printer
            config_zpl = "~JA"
            win32print.StartDocPrinter(hprinter, 1, ("Config ZPL", None, "RAW"))
            win32print.StartPagePrinter(hprinter)
            win32print.WritePrinter(hprinter, config_zpl.encode("latin-1"))
            win32print.EndPagePrinter(hprinter)
            win32print.EndDocPrinter(hprinter)

            # Send the actual ZPL
            win32print.StartDocPrinter(hprinter, 1, ("ULID Label", None, "RAW"))
            win32print.StartPagePrinter(hprinter)
            win32print.WritePrinter(hprinter, zpl_data.encode("latin-1"))
            win32print.EndPagePrinter(hprinter)
            win32print.EndDocPrinter(hprinter)

            win32print.ClosePrinter(hprinter)
            return True

        except Exception as e:
            print(f"Printer error: {e}")
            return False
