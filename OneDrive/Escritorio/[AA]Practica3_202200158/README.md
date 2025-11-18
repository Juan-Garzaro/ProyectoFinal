# Práctica: Árbol de decisión minimalista en Python

## Portada
- Universidad: Universidad Da Vinci de Guatemala 
- Curso: Analisis de Algoritmos
- Práctica: Árbol de Decisión Simple
- Nombre: Juan Garzaro
- Carnet: 202200158
- Fecha: 15 Noviembre 2025

## Objetivo General
Construir y ejecutar un árbol de decisión simple en Python (sin librerías externas) para clasificar números como “Alto” o “Bajo” a partir de un umbral, aplicando de forma rigurosa el flujo de trabajo Gitflow (ramas, commits, PRs, merges y versionado).

## Objetivos Específicos
- Implementar un árbol de decisión minimalista con un único nodo de decisión (umbral) y 2 hojas (“Bajo” / “Alto”).
- Leer un archivo TXT con 1000 números y clasificarlos.
- Generar salidas claras en consola.
- Aplicar Gitflow con ramas feature/*, hotfix/* o bugfix/*, commits significativos, PRs y merge hacia develop y luego a main.
- Documentar con docstrings (PEP-257) y un README.md claro.

## Descripción Técnica
El árbol de decisión es un modelo sencillo en el que cada número es clasificado con base en un umbral fijo (50 por defecto). Si un número es mayor o igual que el umbral, se clasifica como “Alto”; si es menor, se clasifica como “Bajo”. El programa puede generar automáticamente el archivo con 1000 números aleatorios si no existe o está vacío.

## Metodología
El flujo de ejecución es:
1. Iniciar cronómetro.
2. Verificar o generar archivo `data/numeros_1000.txt`.
3. Cargar los números del archivo.
4. Clasificar cada número usando el árbol basado en el umbral.
5. Imprimir resultados con ejemplos, conteos y tiempo total.
6. Finalizar cronómetro y mostrar tiempo total.

## Resultados de Ejecución

Archivo encontrado y listo para usar.  
Números cargados: **1000**

### Ejemplos (primeros 10)

| Número | Clasificación |
|--------|---------------|
| 82     | Alto          |
| 15     | Bajo          |
| 4      | Bajo          |
| 95     | Alto          |
| 36     | Bajo          |
| 32     | Bajo          |
| 29     | Bajo          |
| 18     | Bajo          |
| 95     | Alto          |
| 14     | Bajo          |

### Conteos Totales

| Clasificación | Cantidad |
|---------------|----------|
| Altos         | 513      |
| Bajos         | 487      |

**Tiempo total de ejecución:** 0.0026 segundos


Estos resultados demuestran que el sistema clasifica correctamente y en tiempos adecuados los números según las especificaciones.
## Evidencias
- Capturas de consola y flujos Gitflow en carpeta `/docs/evidencias/`.
- Historial de commits con mensajes claros y ramas gestionadas con Gitflow.

## Conclusiones
La práctica confirmó la implementación y funcionamiento de un árbol de decisión básico para clasificación numérica mediante un umbral. Además, se aplicó el flujo Gitflow para control de versiones, demostrando un manejo organizado y profesional del código fuente. La generación automática de datos y salida clara en consola facilita pruebas y presentación.

---
