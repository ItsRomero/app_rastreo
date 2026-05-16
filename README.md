# Sistema de Rastreo de Vehículos

## Descripción

Este proyecto es una aplicación desarrollada en Python que simula un sistema de rastreo de vehículos utilizando el patrón de diseño **Factory Method**.

El sistema permite registrar diferentes tipos de vehículos, simular su movimiento mediante coordenadas generadas aleatoriamente y mantener un historial de posiciones.

---

## Patrón de Diseño Utilizado

### Factory Method

Se implementa el patrón **Factory Method** para crear objetos de diferentes tipos de vehículos sin depender directamente de sus clases concretas.

- `CreadorVehiculo`: Clase abstracta que define el método `crear_vehiculo()`
- Creadores concretos:
  - `CreadorAutomovil`
  - `CreadorMoto`
  - `CreadorCamion`
  - `CreadorTucTuc`
  - `CreadorTrailer`

Cada creador se encarga de instanciar su tipo específico de vehículo, permitiendo que el sistema sea flexible y fácil de extender.

---

## Tipos de Vehículos Soportados

- Automóvil  
- Moto  
- Camión  
- TucTuc  
- Trailer  

---

## Funcionalidades

- Registro de vehículos por consola  
- Simulación de movimiento (coordenadas GPS aleatorias)  
- Actualización de velocidad y posición  
- Almacenamiento de historial de ubicaciones  
- Listado de vehículos registrados  

---

### Componentes principales

- **Vehiculo (abstracta)**: Define la estructura base  
- **Clases concretas**: Implementan los distintos tipos de vehículos  
- **CreadorVehiculo**: Clase base del Factory Method  
- **SistemaRastreo**: Gestiona la creación y control de la flota  
- **main()**: Punto de entrada con menú interactivo  

---

## Instalación y Ejecución

### Requisitos

- Python 3.x  

### Ejecutar el programa

```bash
python app.py

## Estructura del Proyecto
