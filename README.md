# 🎮 Plickers Kahoot - Sistema de Respuestas Interactivas

Un sistema de respuestas en tiempo real estilo Kahoot usando tarjetas físicas escaneables, similar a Plickers.

## 📋 Características

- ✅ Generación automática de tarjetas PDF con códigos QR únicos
- 📱 App móvil para escanear respuestas con la cámara
- 🖥️ Interfaz de proyección con diseño premium tipo Kahoot
- ⚡ Sincronización en tiempo real
- 🎨 Diseño moderno con animaciones fluidas
- 📊 Estadísticas y resultados en vivo

## 🚀 Cómo Usar

### 1. Generar las Tarjetas

Primero, instala las dependencias de Python:

```bash
pip install reportlab qrcode pillow
```

Luego ejecuta el generador:

```bash
python generate_cards.py
```

Esto generará tarjetas PDF para 30 estudiantes (puedes cambiar el número editando el script). Cada tarjeta tiene:
- ID único del estudiante
- Códigos QR en 4 orientaciones (A, B, C, D)
- Instrucciones de uso

**Imprime las tarjetas** y entrégale una a cada estudiante.

### 2. Configurar la Pantalla de Proyección

Abre `display.html` en tu navegador y proyéctalo en la pantalla grande:

- Se mostrará la pregunta actual
- Las 4 opciones de respuesta (A, B, C, D)
- Resultados en tiempo real
- Temporizador

**Controles disponibles:**
- ✨ **Revelar Respuesta**: Muestra cuál es la correcta
- ➕ **Nueva Pregunta**: Agrega una pregunta personalizada
- ▶️ **Siguiente**: Avanza a la siguiente pregunta

### 3. Escanear con el Móvil

Abre `mobile.html` en tu teléfono:

1. Toca **"🎥 Iniciar Escaneo"**
2. Permite el acceso a la cámara
3. Apunta la cámara hacia las tarjetas levantadas
4. El sistema detectará automáticamente:
   - Qué estudiante está respondiendo
   - Qué respuesta eligió (según la rotación de la tarjeta)

Los resultados aparecerán instantáneamente en la pantalla de proyección.

## 🎯 Flujo de Clase

1. **Preparación**: Genera e imprime las tarjetas, entrégalas a los estudiantes
2. **Proyecta**: Abre `display.html` en el proyector
3. **Lee la pregunta**: Los estudiantes la leen en la pantalla
4. **Responden**: Los estudiantes giran su tarjeta para que la letra correcta quede arriba
5. **Escaneas**: Con tu teléfono (`mobile.html`), escanea las tarjetas levantadas
6. **Resultados**: Los resultados aparecen en tiempo real en el proyector
7. **Revela**: Muestra la respuesta correcta
8. **Siguiente**: Continúa con la siguiente pregunta

## 📱 Cómo Funcionan las Tarjetas

Cada tarjeta tiene 4 secciones con códigos QR:

```
    A
  -----
D |   | B
  -----
    C
```

Cuando el estudiante quiere responder **B**, gira la tarjeta para que **B** quede arriba. El scanner lee el código QR que está visible y detecta:
- El ID del estudiante
- La respuesta elegida

## 🎨 Personalización

### Cambiar el número de tarjetas

Edita `generate_cards.py` línea final:

```python
generate_all_cards(50)  # Cambia a 50 estudiantes
```

### Agregar tus propias preguntas

Edita `display.html` y modifica el array `questions`:

```javascript
const questions = [
    {
        text: "¿Tu pregunta aquí?",
        options: { A: "Opción 1", B: "Opción 2", C: "Opción 3", D: "Opción 4" },
        correct: "B"  // Letra de la respuesta correcta
    },
    // ... más preguntas
];
```

O usa el botón **"➕ Nueva Pregunta"** en la interfaz.

## 🔧 Requisitos Técnicos

### Para generar tarjetas:
- Python 3.x
- Librerías: `reportlab`, `qrcode`, `pillow`

### Para usar las apps web:
- Navegador moderno (Chrome, Firefox, Safari, Edge)
- Para el móvil: acceso a cámara
- **Sincronización en tiempo real con Firebase** (ya configurado, no requiere instalación)
- El móvil y la pantalla pueden estar en dispositivos completamente diferentes

## 💡 Consejos

- **Iluminación**: Asegúrate de tener buena luz para escanear
- **Distancia**: Mantén el teléfono a 30-50cm de las tarjetas
- **Estabilidad**: Si el escaneo falla, acerca/aleja el teléfono lentamente
- **Prueba primero**: Antes de la clase, prueba con algunas tarjetas

## 🎭 Diferencias con Plickers Original

Este sistema se enfoca más en el estilo Kahoot:
- ✅ Diseño colorido y dinámico
- ✅ Temporizador visible
- ✅ Revelar respuestas con animaciones
- ✅ Estadísticas en tiempo real
- ✅ Interfaz más interactiva y gamificada

## 📝 Licencia

Libre para uso educativo. ¡Disfruta enseñando!

---

**¿Tienes preguntas?** Abre un issue o contacta al creador.

🎓 ¡Haz tus clases más interactivas y divertidas!
