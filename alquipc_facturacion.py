import random
import datetime
from enum import Enum
from typing import Dict, List

class TipoAlquiler(Enum):
    """Enum para los tipos de alquiler disponibles"""
    DENTRO_CIUDAD = 1
    FUERA_CIUDAD = 2
    DENTRO_ESTABLECIMIENTO = 3

class Cliente:
    """Clase para manejar la información del cliente"""
    
    def __init__(self, nombre: str, email: str):
        self.nombre = nombre
        self.email = email
        self.id_cliente = self._generar_id_cliente()
        self.fecha_registro = datetime.datetime.now()
    
    def _generar_id_cliente(self) -> str:
        """Genera un ID único para el cliente"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        random_num = random.randint(1000, 9999)
        return f"ALQ{timestamp}{random_num}"
    
    def __str__(self):
        return f"Cliente: {self.nombre} | ID: {self.id_cliente} | Email: {self.email}"

class Alquiler:
    """Clase para manejar los cálculos de alquiler"""
    
    PRECIO_BASE_POR_DIA = 35000
    MINIMO_EQUIPOS = 2
    INCREMENTO_FUERA_CIUDAD = 0.05  # 5%
    DESCUENTO_ESTABLECIMIENTO = 0.05  # 5%
    DESCUENTO_DIA_ADICIONAL = 0.02  # 2%
    
    def __init__(self, cliente: Cliente, tipo_alquiler: TipoAlquiler, 
                 cantidad_equipos: int, dias_iniciales: int):
        self.cliente = cliente
        self.tipo_alquiler = tipo_alquiler
        self.cantidad_equipos = cantidad_equipos
        self.dias_iniciales = dias_iniciales
        self.dias_adicionales = 0
        self.fecha_inicio = datetime.datetime.now()
        
        # Validaciones
        if cantidad_equipos < self.MINIMO_EQUIPOS:
            raise ValueError(f"El mínimo de equipos es {self.MINIMO_EQUIPOS}")
    
    def agregar_dias_adicionales(self, dias: int):
        """Agrega días adicionales al alquiler"""
        if dias < 0:
            raise ValueError("Los días adicionales no pueden ser negativos")
        self.dias_adicionales += dias
    
    def calcular_subtotal(self) -> float:
        """Calcula el subtotal sin descuentos ni incrementos"""
        total_dias = self.dias_iniciales + self.dias_adicionales
        return self.cantidad_equipos * total_dias * self.PRECIO_BASE_POR_DIA
    
    def calcular_incrementos_descuentos(self) -> Dict[str, float]:
        """Calcula todos los incrementos y descuentos aplicables"""
        subtotal = self.calcular_subtotal()
        incrementos_descuentos = {
            'subtotal': subtotal,
            'incremento_fuera_ciudad': 0,
            'descuento_establecimiento': 0,
            'descuento_dias_adicionales': 0
        }
        
        # Incremento por alquiler fuera de la ciudad
        if self.tipo_alquiler == TipoAlquiler.FUERA_CIUDAD:
            incrementos_descuentos['incremento_fuera_ciudad'] = subtotal * self.INCREMENTO_FUERA_CIUDAD
        
        # Descuento por alquiler dentro del establecimiento
        elif self.tipo_alquiler == TipoAlquiler.DENTRO_ESTABLECIMIENTO:
            incrementos_descuentos['descuento_establecimiento'] = subtotal * self.DESCUENTO_ESTABLECIMIENTO
        
        # Descuento por días adicionales
        if self.dias_adicionales > 0:
            dias_adicionales_subtotal = self.cantidad_equipos * self.dias_adicionales * self.PRECIO_BASE_POR_DIA
            incrementos_descuentos['descuento_dias_adicionales'] = dias_adicionales_subtotal * self.DESCUENTO_DIA_ADICIONAL
        
        return incrementos_descuentos
    
    def calcular_total(self) -> float:
        """Calcula el total final a pagar"""
        calculos = self.calcular_incrementos_descuentos()
        total = calculos['subtotal']
        total += calculos['incremento_fuera_ciudad']
        total -= calculos['descuento_establecimiento']
        total -= calculos['descuento_dias_adicionales']
        return max(0, total)  # No permitir totales negativos
    
    def generar_factura(self) -> str:
        """Genera el texto de la factura para envío por email"""
        calculos = self.calcular_incrementos_descuentos()
        total = self.calcular_total()
        
        tipo_alquiler_texto = {
            TipoAlquiler.DENTRO_CIUDAD: "Dentro de la ciudad",
            TipoAlquiler.FUERA_CIUDAD: "Fuera de la ciudad",
            TipoAlquiler.DENTRO_ESTABLECIMIENTO: "Dentro del establecimiento"
        }
        
        factura = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                              ALQUIPC - FACTURA                              ║
║                        Alquiler de Computadores                             ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Cliente: {self.cliente.nombre:<65} ║
║ ID Cliente: {self.cliente.id_cliente:<60} ║
║ Email: {self.cliente.email:<67} ║
║ Fecha: {self.fecha_inicio.strftime('%d/%m/%Y %H:%M'):<65} ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ DETALLES DEL ALQUILER                                                        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Tipo de alquiler: {tipo_alquiler_texto[self.tipo_alquiler]:<60} ║
║ Cantidad de equipos: {self.cantidad_equipos:<60} ║
║ Días iniciales: {self.dias_iniciales:<62} ║
║ Días adicionales: {self.dias_adicionales:<60} ║
║ Total de días: {self.dias_iniciales + self.dias_adicionales:<64} ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ CÁLCULOS                                                                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Subtotal: ${calculos['subtotal']:,.0f}{' ' * (65 - len(f'{calculos['subtotal']:,.0f}'))} ║"""
        
        # Agregar incrementos y descuentos si aplican
        if calculos['incremento_fuera_ciudad'] > 0:
            factura += f"\n║ Incremento fuera de ciudad (5%): +${calculos['incremento_fuera_ciudad']:,.0f}{' ' * (50 - len(f'{calculos['incremento_fuera_ciudad']:,.0f}'))} ║"
        
        if calculos['descuento_establecimiento'] > 0:
            factura += f"\n║ Descuento establecimiento (5%): -${calculos['descuento_establecimiento']:,.0f}{' ' * (50 - len(f'{calculos['descuento_establecimiento']:,.0f}'))} ║"
        
        if calculos['descuento_dias_adicionales'] > 0:
            factura += f"\n║ Descuento días adicionales (2%): -${calculos['descuento_dias_adicionales']:,.0f}{' ' * (50 - len(f'{calculos['descuento_dias_adicionales']:,.0f}'))} ║"
        
        factura += f"""
╠══════════════════════════════════════════════════════════════════════════════╣
║ TOTAL A PAGAR: ${total:,.0f}{' ' * (60 - len(f'{total:,.0f}'))} ║
╚══════════════════════════════════════════════════════════════════════════════╝

Esta factura será enviada por email a: {self.cliente.email}

¡Gracias por elegir ALQUIPC!
Ayudando al mundo con el reciclaje de papel - No imprima este documento.
"""
        
        return factura

class SistemaFacturacion:
    """Sistema principal de facturación"""
    
    def __init__(self):
        self.clientes: List[Cliente] = []
        self.alquileres: List[Alquiler] = []
    
    def registrar_cliente(self, nombre: str, email: str) -> Cliente:
        """Registra un nuevo cliente en el sistema"""
        cliente = Cliente(nombre, email)
        self.clientes.append(cliente)
        return cliente
    
    def crear_alquiler(self, cliente: Cliente, tipo_alquiler: TipoAlquiler, 
                      cantidad_equipos: int, dias_iniciales: int) -> Alquiler:
        """Crea un nuevo alquiler"""
        alquiler = Alquiler(cliente, tipo_alquiler, cantidad_equipos, dias_iniciales)
        self.alquileres.append(alquiler)
        return alquiler
    
    def mostrar_menu_tipos_alquiler(self):
        """Muestra el menú de tipos de alquiler"""
        print("\n" + "="*60)
        print("TIPOS DE ALQUILER DISPONIBLES")
        print("="*60)
        print("1. Dentro de la ciudad")
        print("2. Fuera de la ciudad (+5% incremento)")
        print("3. Dentro del establecimiento (-5% descuento)")
        print("="*60)
    
    def ejecutar(self):
        """Ejecuta el programa principal"""
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                              ALQUIPC                                         ║")
        print("║                        Alquiler de Computadores                              ║")
        print("║                           Sistema de Facturación                             ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        
        while True:
            try:
                print("\n" + "="*60)
                print("MENÚ PRINCIPAL")
                print("="*60)
                print("1. Nuevo alquiler")
                print("2. Agregar días adicionales a alquiler existente")
                print("3. Ver historial de alquileres")
                print("4. Salir")
                print("="*60)
                
                opcion = input("Seleccione una opción (1-4): ").strip()
                
                if opcion == "1":
                    self._procesar_nuevo_alquiler()
                elif opcion == "2":
                    self._procesar_dias_adicionales()
                elif opcion == "3":
                    self._mostrar_historial()
                elif opcion == "4":
                    print("\n¡Gracias por usar ALQUIPC! ¡Hasta luego!")
                    break
                else:
                    print("\n❌ Opción inválida. Por favor seleccione 1, 2, 3 o 4.")
                    
            except ValueError as e:
                print(f"\n❌ Error: {e}")
            except Exception as e:
                print(f"\n❌ Error inesperado: {e}")
    
    def _procesar_nuevo_alquiler(self):
        """Procesa un nuevo alquiler"""
        print("\n" + "="*60)
        print("NUEVO ALQUILER")
        print("="*60)
        
        # Datos del cliente
        nombre = input("Ingrese el nombre del cliente: ").strip()
        if not nombre:
            raise ValueError("El nombre del cliente es obligatorio")
        
        email = input("Ingrese el email del cliente: ").strip()
        if not email or "@" not in email:
            raise ValueError("Debe ingresar un email válido")
        
        # Registrar cliente
        cliente = self.registrar_cliente(nombre, email)
        print(f"\n✅ Cliente registrado con ID: {cliente.id_cliente}")
        
        # Tipo de alquiler
        self.mostrar_menu_tipos_alquiler()
        tipo_opcion = input("Seleccione el tipo de alquiler (1-3): ").strip()
        
        tipo_map = {
            "1": TipoAlquiler.DENTRO_CIUDAD,
            "2": TipoAlquiler.FUERA_CIUDAD,
            "3": TipoAlquiler.DENTRO_ESTABLECIMIENTO
        }
        
        if tipo_opcion not in tipo_map:
            raise ValueError("Debe seleccionar una opción válida (1, 2 o 3)")
        
        tipo_alquiler = tipo_map[tipo_opcion]
        
        # Cantidad de equipos
        cantidad_equipos = int(input(f"Ingrese la cantidad de equipos (mínimo {Alquiler.MINIMO_EQUIPOS}): "))
        
        # Días iniciales
        dias_iniciales = int(input("Ingrese el número de días iniciales de alquiler: "))
        if dias_iniciales <= 0:
            raise ValueError("Los días iniciales deben ser mayor a 0")
        
        # Crear alquiler
        alquiler = self.crear_alquiler(cliente, tipo_alquiler, cantidad_equipos, dias_iniciales)
        
        # Preguntar por días adicionales
        agregar_dias = input("\n¿Desea agregar días adicionales? (s/n): ").strip().lower()
        if agregar_dias in ['s', 'si', 'sí', 'y', 'yes']:
            dias_adicionales = int(input("Ingrese el número de días adicionales: "))
            alquiler.agregar_dias_adicionales(dias_adicionales)
        
        # Mostrar factura
        print("\n" + "="*60)
        print("FACTURA GENERADA")
        print("="*60)
        print(alquiler.generar_factura())
        
        input("\nPresione Enter para continuar...")
    
    def _procesar_dias_adicionales(self):
        """Procesa la adición de días adicionales a un alquiler existente"""
        if not self.alquileres:
            print("\n❌ No hay alquileres registrados.")
            return
        
        print("\n" + "="*60)
        print("AGREGAR DÍAS ADICIONALES")
        print("="*60)
        
        # Mostrar alquileres disponibles
        print("Alquileres disponibles:")
        for i, alquiler in enumerate(self.alquileres, 1):
            print(f"{i}. Cliente: {alquiler.cliente.nombre} | ID: {alquiler.cliente.id_cliente} | "
                  f"Equipos: {alquiler.cantidad_equipos} | Días: {alquiler.dias_iniciales + alquiler.dias_adicionales}")
        
        try:
            seleccion = int(input("\nSeleccione el alquiler (número): ")) - 1
            if seleccion < 0 or seleccion >= len(self.alquileres):
                raise ValueError("Selección inválida")
            
            alquiler = self.alquileres[seleccion]
            dias_adicionales = int(input("Ingrese el número de días adicionales: "))
            
            alquiler.agregar_dias_adicionales(dias_adicionales)
            
            print("\n✅ Días adicionales agregados exitosamente.")
            print("\n" + "="*60)
            print("FACTURA ACTUALIZADA")
            print("="*60)
            print(alquiler.generar_factura())
            
        except (ValueError, IndexError):
            print("\n❌ Selección inválida.")
        
        input("\nPresione Enter para continuar...")
    
    def _mostrar_historial(self):
        """Muestra el historial de alquileres"""
        if not self.alquileres:
            print("\n❌ No hay alquileres registrados.")
            return
        
        print("\n" + "="*60)
        print("HISTORIAL DE ALQUILERES")
        print("="*60)
        
        for i, alquiler in enumerate(self.alquileres, 1):
            total = alquiler.calcular_total()
            print(f"{i}. Cliente: {alquiler.cliente.nombre}")
            print(f"   ID: {alquiler.cliente.id_cliente}")
            print(f"   Equipos: {alquiler.cantidad_equipos} | Días: {alquiler.dias_iniciales + alquiler.dias_adicionales}")
            print(f"   Total: ${total:,.0f}")
            print("-" * 60)
        
        input("\nPresione Enter para continuar...")

def main():
    """Función principal del programa"""
    sistema = SistemaFacturacion()
    sistema.ejecutar()

if __name__ == "__main__":
    main()
