# ALQUIPC - Sistema de Facturación

## Descripción
Sistema de facturación para la empresa ALQUIPC (Alquiler de Computadores) que permite gestionar el alquiler de equipos de cómputo portátiles.

## Características Principales

### Precios y Políticas
- **Precio base**: $35,000 por día por equipo
- **Mínimo de equipos**: 2 equipos obligatorios
- **Tipos de alquiler**:
  - Dentro de la ciudad: Precio base
  - Fuera de la ciudad: +5% incremento por servicio de domicilio
  - Dentro del establecimiento: -5% descuento adicional

### Descuentos
- **Días adicionales**: 2% de descuento por cada día adicional

### Funcionalidades
- Generación automática de ID único para cada cliente
- Cálculo automático de incrementos y descuentos
- Facturación detallada sin impresión (enviada por email)
- Gestión de días adicionales
- Historial de alquileres

## Instalación y Uso

### Requisitos
- Python 3.6 o superior
- No se requieren librerías externas adicionales

### Ejecución
```bash
python alquipc_facturacion.py
```

## Estructura del Programa

### Clases Principales

1. **Cliente**: Maneja la información del cliente y genera ID único
2. **Alquiler**: Realiza todos los cálculos de facturación
3. **SistemaFacturacion**: Controla el flujo principal del programa

### Funcionalidades del Menú

1. **Nuevo alquiler**: Registra un nuevo cliente y crea un alquiler
2. **Agregar días adicionales**: Extiende un alquiler existente
3. **Ver historial**: Muestra todos los alquileres registrados
4. **Salir**: Termina el programa

## Ejemplo de Uso

1. Ejecutar el programa
2. Seleccionar "Nuevo alquiler"
3. Ingresar datos del cliente (nombre y email)
4. Seleccionar tipo de alquiler
5. Especificar cantidad de equipos (mínimo 2)
6. Ingresar días iniciales
7. Opcionalmente agregar días adicionales
8. El sistema genera la factura automáticamente

## Formato de Factura

La factura incluye:
- Información del cliente y ID único
- Detalles del alquiler (tipo, equipos, días)
- Cálculos detallados (subtotal, incrementos, descuentos)
- Total final a pagar
- Nota sobre envío por email

## Política Ambiental

ALQUIPC promueve el reciclaje de papel, por lo que las facturas se envían únicamente por email sin opción de impresión.

## Autor
Sistema desarrollado para ALQUIPC - Alquiler de Computadores
