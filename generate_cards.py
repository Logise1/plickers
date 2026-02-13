#!/usr/bin/env python3
"""
Generador de tarjetas Plickers
Genera tarjetas únicas para cada estudiante con patrones escaneables
"""

from reportlab.lib.pagesizes import A4, letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics import renderPDF
import qrcode
from PIL import Image
import io

def generate_card_pattern(student_id, answer):
    """
    Genera un patrón QR único basado en el ID del estudiante y la respuesta
    answer: 'A', 'B', 'C', 'D' (corresponde a la rotación de la tarjeta)
    """
    data = f"STUDENT:{student_id}|ANSWER:{answer}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    return img

def draw_card_side(c, x, y, size, student_id, answer, answer_letter):
    """
    Dibuja un lado de la tarjeta con el patrón QR y la letra de respuesta
    """
    import tempfile
    import os
    
    # Generar QR code
    qr_img = generate_card_pattern(student_id, answer)
    
    # Guardar temporalmente como archivo
    with tempfile.NamedTemporaryFile(mode='wb', suffix='.png', delete=False) as tmp:
        qr_img.save(tmp, format='PNG')
        tmp_path = tmp.name
    
    try:
        # Dibujar el QR code
        qr_size = size * 0.6
        qr_x = x + (size - qr_size) / 2
        qr_y = y + (size - qr_size) / 2
        c.drawImage(tmp_path, qr_x, qr_y, width=qr_size, height=qr_size)
    finally:
        # Limpiar archivo temporal
        os.unlink(tmp_path)
    
    # Dibujar la letra en la esquina
    c.setFont("Helvetica-Bold", 36)
    c.setFillColor(colors.black)
    letter_x = x + size * 0.1
    letter_y = y + size * 0.85
    c.drawString(letter_x, letter_y, answer_letter)

def generate_student_card(filename, student_id, student_name):
    """
    Genera una tarjeta para un estudiante con 4 orientaciones (A, B, C, D)
    La tarjeta se puede girar para indicar diferentes respuestas
    """
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    # Tamaño de la tarjeta (cuadrado)
    card_size = 15 * cm
    
    # Centrar la tarjeta
    x = (width - card_size) / 2
    y = (height - card_size) / 2
    
    # Título
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2, height - 2*cm, f"Estudiante: {student_name}")
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2, height - 2.7*cm, f"ID: {student_id}")
    
    # Instrucciones
    c.setFont("Helvetica", 10)
    instructions = [
        "INSTRUCCIONES:",
        "1. Gira la tarjeta para que la letra de tu respuesta quede ARRIBA",
        "2. Mantén la tarjeta en alto para que el profesor la escanee",
        "3. A = Arriba, B = Derecha, C = Abajo, D = Izquierda"
    ]
    y_inst = y - 1*cm
    for inst in instructions:
        c.drawString(2*cm, y_inst, inst)
        y_inst -= 0.5*cm
    
    # Dibujar borde de la tarjeta
    c.setStrokeColor(colors.black)
    c.setLineWidth(3)
    c.rect(x, y, card_size, card_size)
    
    # Dibujar las 4 secciones (una por cada respuesta posible)
    # Cada sección tiene un QR que incluye la orientación
    
    # A - Arriba
    draw_card_side(c, x, y + card_size/2, card_size/2, student_id, "A", "A")
    
    # B - Derecha
    c.saveState()
    c.translate(x + card_size, y + card_size/2)
    c.rotate(90)
    draw_card_side(c, 0, -card_size/2, card_size/2, student_id, "B", "B")
    c.restoreState()
    
    # C - Abajo
    c.saveState()
    c.translate(x + card_size, y)
    c.rotate(180)
    draw_card_side(c, 0, -card_size/2, card_size/2, student_id, "C", "C")
    c.restoreState()
    
    # D - Izquierda
    c.saveState()
    c.translate(x, y)
    c.rotate(270)
    draw_card_side(c, 0, -card_size/2, card_size/2, student_id, "D", "D")
    c.restoreState()
    
    # Líneas divisorias
    c.setLineWidth(1)
    c.setStrokeColor(colors.grey)
    # Vertical
    c.line(x + card_size/2, y, x + card_size/2, y + card_size)
    # Horizontal
    c.line(x, y + card_size/2, x + card_size, y + card_size/2)
    
    # Marcar el centro
    center_x = x + card_size/2
    center_y = y + card_size/2
    c.setFillColor(colors.red)
    c.circle(center_x, center_y, 0.3*cm, fill=1)
    
    c.save()
    print(f"[OK] Tarjeta generada: {filename}")

def generate_all_cards(num_students=30):
    """
    Genera tarjetas para todos los estudiantes
    """
    print(f"Generando {num_students} tarjetas...")
    print("-" * 50)
    
    for i in range(1, num_students + 1):
        student_id = f"S{i:03d}"
        student_name = f"Estudiante {i}"
        filename = f"tarjeta_{student_id}.pdf"
        generate_student_card(filename, student_id, student_name)
    
    print("-" * 50)
    print(f"[OK] {num_students} tarjetas generadas exitosamente!")
    print("\nAhora puedes:")
    print("1. Imprimir las tarjetas")
    print("2. Abrir 'mobile.html' en tu telefono para escanear")
    print("3. Abrir 'display.html' en el proyector para mostrar preguntas")

if __name__ == "__main__":
    # Generar 30 tarjetas por defecto
    # Puedes cambiar este número según necesites
    generate_all_cards(30)
