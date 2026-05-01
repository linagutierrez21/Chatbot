import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Chatbot de Sistemas Embebidos", page_icon="🤖")

st.title("🤖 Chatbot Básico - Sistemas Embebidos")
st.write("Haz preguntas sobre sistemas embebidos y el chatbot te responderá de forma básica.")

# Base de respuestas simples
respuestas = {
    "que es un sistema embebido": "Un sistema embebido es un sistema computacional diseñado para realizar una función específica dentro de un dispositivo más grande.",
    "ejemplos": "Algunos ejemplos son: microondas, lavadoras automáticas, sistemas de frenos ABS, televisores inteligentes y dispositivos IoT.",
    "arduino": "Arduino es una plataforma de hardware y software libre usada para desarrollar proyectos electrónicos y sistemas embebidos de forma sencilla.",
    "raspberry pi": "Raspberry Pi es una mini computadora de bajo costo que puede usarse en automatización, robótica y proyectos de sistemas embebidos.",
    "microcontrolador": "Un microcontrolador es un circuito integrado que contiene procesador, memoria y puertos de entrada/salida para controlar dispositivos electrónicos.",
    "sensores": "Los sensores permiten detectar cambios físicos como temperatura, luz, movimiento o distancia y enviar esa información al sistema embebido.",
    "actuadores": "Los actuadores son dispositivos que realizan una acción física, como motores, relés, LEDs o servomotores."
}

# Entrada del usuario
pregunta = st.text_input("Escribe tu pregunta:")

if pregunta:
    pregunta = pregunta.lower()
    respuesta_encontrada = False

    for clave in respuestas:
        if clave in pregunta:
            st.success(respuestas[clave])
            respuesta_encontrada = True
            break

    if not respuesta_encontrada:
        st.warning("Lo siento, aún no tengo respuesta para esa pregunta sobre sistemas embebidos.")

st.markdown("---")
st.write("Desarrollado en Streamlit para aprendizaje de Sistemas Embebidos 🚀")
