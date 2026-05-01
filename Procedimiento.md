# Chatbot Básico sobre Sistemas Embebidos con Streamlit

## Descripción del Proyecto

Este proyecto consiste en el desarrollo de un chatbot básico utilizando Python y Streamlit, enfocado en el tema de sistemas embebidos.

El objetivo principal fue crear una aplicación web sencilla que permita al usuario realizar preguntas relacionadas con sistemas embebidos y recibir respuestas automáticas predefinidas.

Se utilizó Streamlit como herramienta principal, ya que permite crear interfaces web de forma rápida y sencilla usando únicamente Python, sin necesidad de utilizar HTML, CSS o JavaScript.

---

## Objetivo

Diseñar e implementar un chatbot interactivo que responda preguntas básicas sobre sistemas embebidos, permitiendo reforzar conceptos relacionados con microcontroladores, sensores, actuadores, Arduino y Raspberry Pi.

---

## Tecnologías Utilizadas

* Python
* Streamlit
* Visual Studio Code
* GitHub
* Streamlit Community Cloud

---

## Funcionamiento del Chatbot

El chatbot funciona mediante un diccionario de palabras clave previamente definidas en el código.

Cuando el usuario escribe una pregunta, el sistema convierte el texto a minúsculas y busca coincidencias con palabras como:

* sistema embebido
* Arduino
* Raspberry Pi
* microcontrolador
* sensores
* actuadores

Si encuentra coincidencia, muestra una respuesta relacionada.

Si no encuentra una respuesta disponible, muestra un mensaje indicando que aún no tiene información para esa consulta.

---

## Código Principal

El archivo principal del proyecto es:

```python
chatbot.py
```

Además, se creó el archivo:

```txt
requirements.txt
```

Con el siguiente contenido:

```txt
streamlit
```

Este archivo permite que Streamlit Cloud instale automáticamente las dependencias necesarias al momento de publicar el proyecto.

---

## Ejecución Local

Para ejecutar el proyecto de forma local se utiliza el siguiente comando en la terminal:

```bash
streamlit run chatbot.py
```

Esto genera una dirección local como:

```bash
http://localhost:8501
```
<img width="1023" height="770" alt="image" src="https://github.com/user-attachments/assets/b3266eb4-b846-4e1b-ab89-98a23cb340a2" />

Este enlace funciona únicamente en el computador local donde se ejecuta el proyecto.

---

## Publicación Online

Para facilitar la revisión del proyecto por parte del profesor, el chatbot fue preparado para ser publicado mediante Streamlit Community Cloud.

El proceso consistió en:

1. Crear el proyecto en Visual Studio Code
2. Crear el archivo `requirements.txt`
3. Subir los archivos al repositorio de GitHub
4. Conectar GitHub con Streamlit Cloud
5. Realizar el despliegue (Deploy)
6. Obtener un enlace web público accesible desde cualquier equipo

Esto permite compartir el proyecto mediante un enlace real en internet sin necesidad de instalar Python o Streamlit.

<img width="1919" height="1013" alt="image" src="https://github.com/user-attachments/assets/77d6c3c2-3bfb-4741-9332-f06f34e46690" />

---

## Ejemplos de Preguntas

El usuario puede realizar preguntas como:

* ¿Qué es un sistema embebido?
* ¿Qué es Arduino?
* ¿Qué es Raspberry Pi?
* ¿Qué son los sensores?
* ¿Qué son los actuadores?
* Dame ejemplos de sistemas embebidos

<img width="1609" height="783" alt="image" src="https://github.com/user-attachments/assets/c7858118-d335-4389-baf9-ef7a36b921ba" />

---

## Conclusión

Este proyecto permitió aplicar conceptos básicos de programación, automatización e interacción hombre-máquina mediante el desarrollo de un chatbot funcional.

Además, permitió comprender el uso de Streamlit como una herramienta útil para crear aplicaciones web rápidas orientadas a proyectos académicos, tecnológicos y de sistemas embebidos.

El desarrollo de este chatbot representa una introducción práctica al uso de asistentes virtuales aplicados al área de la electrónica y la automatización.
