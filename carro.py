class Carro:
    def __init__(self, placa, tipo, color):
        self.placa= placa
        self.tipo = tipo
        self.color = color
        
    def get_placa(self):
            return self.placa
    def set_placa(self,placa_nueva):
            self.placa = placa_nueva

    def get_tipo(self):
                return self.tipo
    def set_tipo(self,tipo_nuevo):
                self.tipo = tipo_nuevo
                
    def get_color(self):
                    return self.color
    def set_color(self,color_nuevo):
                    self.color= color_nuevo
                    
    def imrimir_datos(self):
        print(f"placa carro:{self.placa}")
        print(f"tipo carro:{self.tipo}")
        print(f"color del carro:{self.color}")
       