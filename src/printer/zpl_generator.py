"""
ZPL (Zebra Programming Language) generator for Honeywell Intermec printers.
"""
class ZPLGenerator:
    def __init__(self, dpi=203):
        self.dpi = dpi

    def generate_qr_code(self, ulid, x_pos=20, y_pos=20, module_size=10):
        """
        Generate ZPL code for a QR code containing the ULID.

        Args:
            ulid (str): The ULID to encode in the QR code
            x_pos (int): X position in dots
            y_pos (int): Y position in dots
            module_size (int): QR module size (1–10, max allowed by printer)

        Returns:
            str: ZPL code for the QR code
        """
        # ^BQN,2,<module_size>
        zpl_code = f"""^FO{x_pos},{y_pos}
^BQN,2,{module_size}
^FDMA,{ulid}^FS"""
        return zpl_code

    def generate_label(self, ulid, module_size=10, include_text=False):
        """
        Generate complete ZPL label with a QR code.

        Args:
            ulid (str): The ULID to print
            module_size (int): QR module size (1–10, controls size)
            include_text (bool): Whether to include the ULID as text below the QR code

        Returns:
            str: Complete ZPL code for the label
        """
        # Label size: 4x3 inches → 812x609 dots
        label_width = 812
        label_height = 609

        # Aproximar tamaño real del QR (cada módulo son ~module_size dots * 21 módulos QR básico)
        qr_pixel_size = module_size * 21  

        # Calcular posición centrada
        # qr_x = (label_width - qr_pixel_size) // 2
        qr_x = 50
        # qr_y = (label_height - qr_pixel_size) // 2
        qr_y = 50

        zpl_code = "^XA"  # Start label
        zpl_code += self.generate_qr_code(ulid, qr_x, qr_y, module_size)

        # Texto opcional (deshabilitado por defecto)
        if include_text:
            text_x = qr_x
            text_y = qr_y + qr_pixel_size + 20
            zpl_code += f"^FO{text_x},{text_y}^A0N,30,30^FD{ulid}^FS"

        zpl_code += "^XZ"  # End label
        return zpl_code
