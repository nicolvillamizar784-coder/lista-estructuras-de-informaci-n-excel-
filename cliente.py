class Cliente:
    def __init__(self, nombre,cedula,tipo_cliente):
        self.nombre = nombre
        self.cedula = cedula
        self.tipo_cliente = tipo_cliente
        
    def get_nombre(self):
        return self.nombre
    def set_nombre(self,nombre_nuevo):
        self.nombre = nombre_nuevo
        
        
    def get_cedula(self):
        return self.cedula
    def set_cedula(self,cedula_nueva):
        self.cedula = cedula_nueva
        
        
    def get_tipo_cliente(self):
        return self.tipo_cliente
    def set_tipo_cliente(self,nuevo_tipo_cliente):
        self.tipo_cliente = nuevo_tipo_cliente
        
        
        
    def imrimir_datos(self):
        print(f"Nombre cliente:{self.nombre}")
        print(f"cedula cliente:{self.cedula}")
        print(f"tipo de cliente:{self.tipo_cliente}")
        
        