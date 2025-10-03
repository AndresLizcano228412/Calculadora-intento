class Matematicas:

    def fun_sumar(self, numero_uno, numero_dos):
        return numero_uno + numero_dos

    def fun_restar(self, numero_uno, numero_dos):
        return numero_uno - numero_dos

    def fun_multiplicar(self, numero_uno, numero_dos):
        return numero_uno * numero_dos

    def fun_dividir(self, numero_uno, numero_dos):
        try:
            if numero_dos == 0:
                return "Error: no se puede dividir por cero..."
            return numero_uno / numero_dos
        except Exception as e:
            return f"Error en la division: {str(e)}"
