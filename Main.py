import tkinter as tk
import tkinter.messagebox as messagebox

DINERO = []
main = None
opciones = None
password = "SERSAPROSA"
def main():
    global main
    main = tk.Tk()
    main.title("Cajero automatico")
    main.geometry("500x500")
    main.resizable(False, False)

    tk.Label(main, text="BIENVENIDO AL CAJERO AUTOMATICO", font=("Arial", 16)).pack(pady=10)
    tk.Label(main, text="Por favor, inserte su tarjeta", font=("Arial", 12)).pack(pady=10)
    tk.Button(main, text="Insertar tarjeta", font=("Arial", 12), width=20, command=solicitar_pin).pack(pady=10)
    tk.Button(main, text="Abasteser cajero", font=("Arial", 12), width=20, command=lambda:[validar_password(), main.withdraw()]).pack(pady=10)
    tk.Button(main, text="Salir", width=20, command=main.quit).pack(pady=10)
    main.mainloop()


def opciones():
    global DINERO
    global opciones
    opciones = tk.Tk()
    opciones.title("Opciones")
    opciones.geometry("500x500")
    opciones.resizable(False, False)

    tk.Label(opciones, text="Por favor seleccione una opcion", font=("Arial", 12)).pack(pady=10)
    tk.Button(opciones, text="Consulta de saldo", width=20, font=("Arial", 12), command=lambda: [consulta_saldo(DINERO), opciones.withdraw()]).pack(pady=10)
    tk.Button(opciones, text="Retiro de dinero", width=20, font=("Arial", 12), command=lambda: [retiros(DINERO), opciones.withdraw()]).pack(pady=10)
    tk.Button(opciones, text="Deposito", width=20, font=("Arial", 12), command=lambda:[deposito(DINERO), opciones.withdraw()]).pack(pady=10)
    tk.Button(opciones, text="Salir", width=20, command=lambda: [opciones.destroy(), main.deiconify()]).pack(pady=10)
    opciones.mainloop()

def solicitar_pin():
    main.withdraw()
    pin = "12345"
    intentos = 0
    ventana_pin = tk.Toplevel()
    ventana_pin.title("Solicitar pin")
    ventana_pin.geometry("500x500")
    ventana_pin.resizable(False, False)
    tk.Label(ventana_pin, text="Ingrese su pin", font=("Arial", 12)).pack(pady=10)
    pinUser = tk.Entry(ventana_pin)
    pinUser.pack(pady=10)
    def validarPin():
        nonlocal intentos
        if pinUser.get() == pin:
            ventana_pin.destroy()
            messagebox.showinfo("Ingreso", "Pin correcto")
            opciones()
            main.deiconify()
            
        else:
            messagebox.showerror("Error", "Pin incorrecto")
            intentos += 1
            if intentos == 3:
                ventana_pin.destroy()
                messagebox.showerror("Error", "Pin incorrecto, se ha bloqueado la tarjeta")
                main.deiconify()
    tk.Button(ventana_pin, text="Ingresar", font=("Arial", 12), width=20, command=validarPin).pack(pady=10)

def consulta_saldo(DINERO):
    global opciones
    consulta = tk.Toplevel()
    consulta.title("Consulta de saldo")
    consulta.geometry("500x500")
    consulta.resizable(False, False)
    tk.Label(consulta, text="Consulta de saldo", font=("Arial", 12)).pack(pady=10)
    saldo_total = 0
    for i in DINERO:
        saldo_total += i["cantidad"]* i["denominacion"]
    tk.Label(consulta, text=f"Saldo total: {saldo_total}", font=("Arial", 12)).pack(pady=10)
    tk.Button(consulta, text="Realizar otra operacion", width=20, command=lambda: [consulta.destroy(), opciones.deiconify()]).pack(pady=10)

def deposito(DINERO):
    global opciones
    deposito = []
    depositoVentana = tk.Toplevel()
    depositoVentana.title("Deposito")
    depositoVentana.geometry("500x500")
    depositoVentana.resizable(False, False)
    tk.Label(depositoVentana, text="Ingrese monto a depositar", font=("Arial", 12)).pack(pady=10)
    tk.Label(depositoVentana, text= "Billetes de 5", font=("Arial", 12)).pack(pady=10)

    billetes5 = tk.Entry(depositoVentana)
    billetes5.pack(pady=10)

    tk.Label(depositoVentana, text= "Billetes de 10", font=("Arial", 12)).pack(pady=10)
    billetes10 = tk.Entry(depositoVentana)
    billetes10.pack(pady=10)

    tk.Label(depositoVentana, text= "Billetes de 20", font=("Arial", 12)).pack(pady=10)
    billetes20 = tk.Entry(depositoVentana)
    billetes20.pack(pady=10)

    tk.Label(depositoVentana, text= "Billetes de 50", font=("Arial", 12)).pack(pady=10)
    billetes50 = tk.Entry(depositoVentana)
    billetes50.pack(pady=10)

    def depositar():
        try:
            cant5 = int(billetes5.get() or 0)
            cant10 = int(billetes10.get() or 0)
            cant20 = int(billetes20.get() or 0)
            cant50 = int(billetes50.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Ingrese solo números")
            return

        if cant5 < 0 or cant10 < 0 or cant20 < 0 or cant50 < 0:
            messagebox.showerror("Error", "Monto no valido")
            return
        if cant5*5 + cant10*10 + cant20*20 + cant50*50 > 900:
            messagebox.showerror("Error", "Monto no valido")
            return
        
        if cant5 > 0:
            DINERO.append({"denominacion": 5, "cantidad": cant5})
        if cant10 > 0:
            DINERO.append({"denominacion": 10, "cantidad": cant10})
        if cant20 > 0:
            DINERO.append({"denominacion": 20, "cantidad": cant20})
        if cant50 > 0:
            DINERO.append({"denominacion": 50, "cantidad": cant50})
            
        messagebox.showinfo("Deposito", "Deposito realizado exitosamente")
        depositoVentana.withdraw()
        opciones.deiconify()
        print(DINERO)
        return

    tk.Button(depositoVentana, text="Realizar deposito", width=20, command=lambda:[depositar(), opciones.deiconify()]).pack(pady=10)
    tk.Button(depositoVentana, text="Salir", width=20, command=lambda:[depositoVentana.withdraw(), opciones.deiconify()]).pack(pady=10)
    
def retiros(DINERO):
    global opciones
    retirosVentana = tk.Toplevel()
    retirosVentana.title("Retiros")
    retirosVentana.geometry("500x500")
    retirosVentana.resizable(False, False)

    tk.Label(retirosVentana, text="Ingrese monto a retirar", font=("Arial", 12)).pack(pady=10)
    retiro = tk.Entry(retirosVentana)
    retiro.pack(pady=10)

    def retirar():
        try:
            monto_retirar = int(retiro.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Ingrese solo números")
            return

        if monto_retirar <= 0:
            messagebox.showerror("Error", "Monto no valido")
            return
        if monto_retirar > 900:
            messagebox.showerror("Error", "Monto no valido")
            return

        saldo_total = 0
        for i in DINERO:
            saldo_total += i["cantidad"]* i["denominacion"]
        if monto_retirar > saldo_total:
            messagebox.showerror("Error", "Saldo insuficiente")
            return

        restante = monto_retirar
        billetes_usados = []

        # Ordenar de mayor a menor denominación
        for i in sorted(DINERO, key=lambda x: x["denominacion"], reverse=True):
            denom = i["denominacion"]
            max_billetes = restante // denom
            if max_billetes > 0:
                usar = min(max_billetes, i["cantidad"])
                if usar > 0:
                    i["cantidad"] -= usar
                    restante -= usar * denom
                    billetes_usados.append((denom, usar))

        if restante > 0:
            messagebox.showerror("Error", "No se puede realizar el retiro con las denominaciones disponibles")
            return

        # Mostrar detalle de billetes usados
        detalle = "\n".join([f"{cant} billete(s) de {denom}" for denom, cant in billetes_usados])
        messagebox.showinfo("Retiro", f"Retiro realizado exitosamente:\n{detalle}")

        retirosVentana.destroy()
        opciones.deiconify()
        return
    tk.Button(retirosVentana, text="Realizar retiro", width=20, command=lambda:[retirar(), opciones.deiconify()]).pack(pady=10)
    tk.Button(retirosVentana, text="Salir", width=20, command=lambda:[retirosVentana.withdraw(), opciones.deiconify()]).pack(pady=10)

def validar_password():
    global password
    global main
    ventana_validar_pas = tk.Toplevel()
    ventana_validar_pas.title("Validar contraseña")
    ventana_validar_pas.geometry("500x500")
    ventana_validar_pas.resizable(False, False)

    tk.Label(ventana_validar_pas, text="Ingrese contraseña", font=("Arial", 12)).pack(pady=10)
    sersepass = tk.Entry(ventana_validar_pas, show="*")
    sersepass.pack(pady=10)

    def comprobar_password():
        if sersepass.get() == password:
            abastecerCajero()
            ventana_validar_pas.destroy()
            return
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")
            return
    

    tk.Button(ventana_validar_pas, text="Validar", width=20, command=lambda:[comprobar_password(), ventana_validar_pas.destroy()]).pack(pady=10)
    tk.Button(ventana_validar_pas, text="Salir", width=20, command=lambda:[ventana_validar_pas.destroy(), main.deiconify()]).pack(pady=10)

def abastecerCajero():
    global DINERO
    global main
    DINERO = []
    ventanaAbastecer = tk.Toplevel()
    ventanaAbastecer.title("Abastecer cajero")
    ventanaAbastecer.geometry("500x500")
    ventanaAbastecer.resizable(False, False)

    tk.Label(ventanaAbastecer, text="Bandeja de billetes de 5", font=("Arial", 12)).pack(pady=10)
    billetes5 = tk.Entry(ventanaAbastecer)
    billetes5.pack(pady=10)

    tk.Label(ventanaAbastecer, text="Bandeja de billetes de 10", font=("Arial", 12)).pack(pady=10)
    billetes10 = tk.Entry(ventanaAbastecer)
    billetes10.pack(pady=10)

    tk.Label(ventanaAbastecer, text="Bandeja de billetes de 20", font=("Arial", 12)).pack(pady=10)
    billetes20 = tk.Entry(ventanaAbastecer)
    billetes20.pack(pady=10)

    tk.Label(ventanaAbastecer, text="Bandeja de billetes de 50", font=("Arial", 12)).pack(pady=10)
    billetes50 = tk.Entry(ventanaAbastecer)
    billetes50.pack(pady=10)

    def abastecer():
        try:
            cant5 = int(billetes5.get() or 0)
            cant10 = int(billetes10.get() or 0)
            cant20 = int(billetes20.get() or 0)
            cant50 = int(billetes50.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Ingrese solo números")
            return

        if cant5 < 0 or cant10 < 0 or cant20 < 0 or cant50 < 0:
            messagebox.showerror("Error", "Monto no valido")
            return
        if cant5 > 100 or cant10 > 100 or cant20 > 100 or cant50 > 100:
            messagebox.showerror("Error", "Monto no valido")
            return
        DINERO.append({"denominacion": 5, "cantidad": cant5})
        DINERO.append({"denominacion": 10, "cantidad": cant10})
        DINERO.append({"denominacion": 20, "cantidad": cant20})
        DINERO.append({"denominacion": 50, "cantidad": cant50})

        messagebox.showinfo("Abastecimiento", "Cajero abastecido exitosamente")
        print(DINERO)
        ventanaAbastecer.withdraw()
        main.deiconify()
        return
    tk.Button(ventanaAbastecer, text="Realizar abastecimiento", width=20, command=lambda:[abastecer(), main.deiconify()]).pack(pady=10)
    tk.Button(ventanaAbastecer, text="Salir", width=20, command=lambda:[ventanaAbastecer.withdraw(), main.deiconify()]).pack(pady=10)

""" def abastecerCajero():
    global DINERO
    DINERO = []
    for i in range(10):
        DINERO.append({"denominacion": 50, "cantidad": 100})
        DINERO.append({"denominacion": 20, "cantidad": 100})
        DINERO.append({"denominacion": 10, "cantidad": 100})
        DINERO.append({"denominacion": 5, "cantidad": i})
    messagebox.showinfo("Abastecimiento", "Cajero abastecido exitosamente")
    return """

main()