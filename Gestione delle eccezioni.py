#Crea una classe Divisione con un metodo dividi(a, b) che gestisca la divisione per zero
#Crea una classe Persona che sollevi un ValueError se l'età inserita è negativa.
#Crea una classe Banca con metodo preleva(). Se il saldo non basta, solleva un'eccezione

class Divisione:
    def dividi(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Errore: Divisione per zero non consentita."
        
class Persona:
    def __init__(self, nome, eta):
        self.nome = nome
        if eta < 0:
            raise ValueError("Errore: L'età non può essere negativa.")
        self.eta = eta

class Banca:
    def __init__(self, saldo):
        self.saldo = saldo

    def preleva(self, importo):
        if importo > self.saldo:
            raise Exception("Errore: Saldo insufficiente per il prelievo.")
        self.saldo -= importo
        return self.saldo

# Esempi di utilizzo delle classi
# Divisione
divisione = Divisione()
print(divisione.dividi(10, 2))  # Output: 5.0
print(divisione.dividi(10, 0))  # Output: Errore: Divisione per zero non consentita.

# Persona
try:
    persona = Persona("Mario", -5)
except ValueError as e:
    print(e)  # Output: Errore: L'età non può essere negativa.

# Banca
banca = Banca(1000)
try:
    print(banca.preleva(500))  # Output: 500
    print(banca.preleva(600))  # Raises Exception: Errore: Saldo insufficiente per il prelievo. 
finally:
    print(f"Saldo finale: {banca.saldo}")  # Output: Saldo finale: 500
