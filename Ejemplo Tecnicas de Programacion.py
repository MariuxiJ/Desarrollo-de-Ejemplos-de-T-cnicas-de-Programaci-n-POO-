# =========================================================
# CLASE BASE: Empleado (Abstracción y Encapsulación)
# =========================================================
class Empleado:
    """
    Clase base para cualquier empleado en la empresa de marketing.
    Aplica Abstracción y Encapsulación de atributos.
    """
    def __init__(self, nombre, id_empleado, salario_base):
        # Encapsulación
        self.__nombre = nombre
        self.__id_empleado = id_empleado
        self.__salario_base = salario_base
        
    # Abstracción: Métodos públicos para acceder a datos clave (Getters)
    def obtener_nombre(self):
        return self.__nombre

    def obtener_id(self):
        return self.__id_empleado
    
    # Polimorfismo: Método base de cálculo 
    def calcular_salario_mensual(self):
        """Calcula el salario mensual base (para Empleados de Planta)."""
        return self.__salario_base

    def mostrar_datos(self):
        """Muestra los atributos básicos del empleado."""
        print(f"\n--- Empleado: {self.obtener_nombre()} ---")
        print(f"ID: {self.obtener_id()}")
        print(f"Salario Base: ${self.__salario_base:.2f}")

# =========================================================
# CLASES HIJAS (Herencia y Polimorfismo)
# =========================================================

class Administrador(Empleado):
    """
    Hereda de Empleado (Herencia) y aplica Polimorfismo en el cálculo del salario.
    Cargos: Administrador (Carlos Carrion).
    """
    def __init__(self, nombre, id_empleado, salario_base, bono_gestion):
        # Herencia: Llama al constructor del padre
        super().__init__(nombre, id_empleado, salario_base)
        self.bono_gestion = bono_gestion # Atributo específico
        
    # Polimorfismo: Sobreescribe el método de cálculo
    def calcular_salario_mensual(self):
        salario_base = super().calcular_salario_mensual()
        return salario_base + self.bono_gestion

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Cargo: Administrador")
        print(f"Bono por Gestión: ${self.bono_gestion:.2f}")

class Gerente(Empleado):
    """
    Hereda de Empleado (Herencia) y aplica Polimorfismo en el cálculo del salario.
    Cargos: Gerente (Emilia Sanchez).
    """
    def __init__(self, nombre, id_empleado, salario_base, porcentaje_comision):
       
        super().__init__(nombre, id_empleado, salario_base)
        self.porcentaje_comision = porcentaje_comision # Atributo específico

    # Polimorfismo
    def calcular_salario_mensual(self):
        salario_base = super().calcular_salario_mensual()
        comision = salario_base * (self.porcentaje_comision / 100)
        return salario_base + comision

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Cargo: Gerente")
        print(f"Comisión: {self.porcentaje_comision}% del Salario Base")

# =========================================================
# FUNCIÓN POLIMÓRFICA Y EJECUCIÓN DEL PROGRAMA
# =========================================================

def procesar_nomina(lista_empleados):
    """
    Función que demuestra el Polimorfismo al llamar a calcular_salario_mensual() 
    en diferentes tipos de objetos.
    """
    print("\n================== NÓMINA EMPRESA DE MARKETING ==================")
    for emp in lista_empleados:
        # El Polimorfismo asegura que se use la fórmula correcta para cada cargo
        salario = emp.calcular_salario_mensual() 
        emp.mostrar_datos()
        print(f"SALARIO TOTAL A PAGAR: ${salario:.2f}")
        print("----------------------------------------------------------")


# 1. Creación de Objetos (Instancias de las clases)
# Empleado de Planta (Maria Shingre): Usa la clase base Empleado
empleado_planta = Empleado("Maria Shingre", "EP-103", 2000.00) 

# Administrador (Carlos Carrion): Usa la clase Administrador
administrador = Administrador("Carlos Carrion", "AD-205", 3000.00, 450.00)

# Gerente (Emilia Sanchez): Usa la clase Gerente
gerente = Gerente("Emilia Sanchez", "GR-301", 5000.00, 15.0) # 15% de comisión

# 2. Ejecución Polimórfica:
nomina_del_mes = [gerente, administrador, empleado_planta]
procesar_nomina(nomina_del_mes)