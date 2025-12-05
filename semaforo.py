import tkinter as tk
from datetime import datetime
import time

class EntornoSemaforo:
    def __init__(self, root):
        self.root = root
        self.estado_luces = {"NS": "GREEN", "EO": "RED"}
        self.coches_esperando_EO = False 
        self.coches_esperando_NS = False
        self.tiempo_inicio_verde_NS = time.time()
        self.tiempo_inicio_verde_EO = time.time()
        self.TIEMPO_MINIMO_VERDE = 5 # Segundos mínimos

        # --- GUI Setup ---
        root.title("Agente Semáforo Basado en Modelo Avanzado")
        root.geometry("550x600")
        root.configure(bg="#f0f0f0") 

        # Frame Principal para los semáforos
        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(pady=10)

        # Frame Norte/Sur
        frame_ns = tk.Frame(main_frame, bg="white", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
        frame_ns.pack(side=tk.LEFT, padx=20)
        tk.Label(frame_ns, text="DIRECCIÓN NORTE/SUR", font=("Helvetica", 14, "bold"), bg="white").pack(pady=5)
        self.label_ns = tk.Label(frame_ns, text="GREEN", font=("Helvetica", 36, "bold"), fg="green", bg="white", width=5)
        self.label_ns.pack(pady=10)
        self.label_coches_ns = tk.Label(frame_ns, text=f"Coches: NO", fg="grey", bg="white")
        self.label_coches_ns.pack()

        # Frame Este/Oeste
        frame_eo = tk.Frame(main_frame, bg="white", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
        frame_eo.pack(side=tk.RIGHT, padx=20)
        tk.Label(frame_eo, text="DIRECCIÓN ESTE/OESTE", font=("Helvetica", 14, "bold"), bg="white").pack(pady=5)
        self.label_eo = tk.Label(frame_eo, text="RED", font=("Helvetica", 36, "bold"), fg="red", bg="white", width=5)
        self.label_eo.pack(pady=10)
        self.label_coches_eo = tk.Label(frame_eo, text=f"Coches: NO", fg="grey", bg="white")
        self.label_coches_eo.pack()

        # Indicador de Tiempo Actual
        self.label_tiempo = tk.Label(root, text="Tiempo en verde actual: 0s", font=("Helvetica", 12), bg="#f0f0f0")
        self.label_tiempo.pack(pady=10)
        
        # Controles
        control_frame = tk.Frame(root, bg="#f0f0f0")
        control_frame.pack(pady=10)
        tk.Button(control_frame, text="Simular Coche EO", command=self.simular_coche_eo, bg="#ff9900").pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Simular Coche NS", command=self.simular_coche_ns, bg="#ff9900").pack(side=tk.LEFT, padx=5)
        
        # Guardamos la referencia a este botón
        self.boton_inicio_auto = tk.Button(control_frame, text="Iniciar Simulación Automática", command=self.iniciar_ciclo_automatico, bg="#4CAF50", fg="white")
        self.boton_inicio_auto.pack(side=tk.LEFT, padx=5)

        # Área de Registro
        tk.Label(root, text="Registro de Eventos:", font=("Helvetica", 12, "bold"), bg="#f0f0f0").pack(pady=5)
        self.log_area = tk.Text(root, height=10, width=60, bg="white", relief=tk.SUNKEN, borderwidth=1)
        self.log_area.pack(pady=10)
        
    def percibir(self):
        return self.estado_luces, self.coches_esperando_EO, self.coches_esperando_NS

    def log_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_area.insert(tk.END, log_entry)
        self.log_area.see(tk.END)

    def modificar_estado_luces(self, ns_color, eo_color, accion_realizada):
        self.estado_luces["NS"] = ns_color
        self.estado_luces["EO"] = eo_color
        
        self.label_ns.config(text=ns_color, fg=ns_color.lower())
        self.label_eo.config(text=eo_color, fg=eo_color.lower())
        
        self.log_message(f"Acción del Agente: {accion_realizada}")

    def simular_coche_eo(self):
        self.coches_esperando_EO = True
        self.label_coches_eo.config(text=f"Coches: SÍ", fg="red")
        self.log_message("Simulación: Nuevo coche detectado en Este/Oeste.")

    def simular_coche_ns(self):
        self.coches_esperando_NS = True
        self.label_coches_ns.config(text=f"Coches: SÍ", fg="red")
        self.log_message("Simulación: Nuevo coche detectado en Norte/Sur.")
        
    def iniciar_ciclo_automatico(self):
        self.log_message("Ciclo automático iniciado. El agente revisará el tráfico cada segundo.")
        # Usamos la referencia guardada para desactivar el botón
        self.boton_inicio_auto.config(state=tk.DISABLED) 
        self.root.after(1000, mi_agente.ciclo_agente_automatico)


class AgenteSemaforoAvanzado:
    def __init__(self, entorno_gui):
        self.entorno = entorno_gui
        self.tiempo_inicio_verde_NS = time.time()
        self.tiempo_inicio_verde_EO = time.time()
        self.TIEMPO_MINIMO_VERDE = 5

    def ciclo_agente_automatico(self):
        self.actuar_con_reglas_complejas()
        self.actualizar_tiempo_ui()
        self.entorno.root.after(1000, self.ciclo_agente_automatico)

    def actualizar_tiempo_ui(self):
        luces_actuales, _, _ = self.entorno.percibir()
        tiempo_actual = time.time()
        
        if luces_actuales["NS"] == "GREEN":
            tiempo_verde = int(tiempo_actual - self.tiempo_inicio_verde_NS)
            self.entorno.label_tiempo.config(text=f"NS lleva en verde: {tiempo_verde}s (Mínimo: {self.TIEMPO_MINIMO_VERDE}s)")
        elif luces_actuales["EO"] == "GREEN":
            tiempo_verde = int(tiempo_actual - self.tiempo_inicio_verde_EO)
            self.entorno.label_tiempo.config(text=f"EO lleva en verde: {tiempo_verde}s (Mínimo: {self.TIEMPO_MINIMO_VERDE}s)")

    def actuar_con_reglas_complejas(self):
        luces_actuales, coches_eo, coches_ns = self.entorno.percibir()
        tiempo_actual = time.time()

        if luces_actuales["NS"] == "GREEN":
            tiempo_verde = tiempo_actual - self.tiempo_inicio_verde_NS
            if tiempo_verde >= self.TIEMPO_MINIMO_VERDE and coches_eo:
                self.entorno.modificar_estado_luces("RED", "GREEN", "Cambiando a EO.")
                self.tiempo_inicio_verde_EO = time.time() 
                self.entorno.coches_esperando_EO = False
                self.entorno.label_coches_eo.config(text=f"Coches: NO", fg="grey")

        elif luces_actuales["EO"] == "GREEN":
            tiempo_verde = tiempo_actual - self.tiempo_inicio_verde_EO
            if tiempo_verde >= self.TIEMPO_MINIMO_VERDE and coches_ns:
                self.entorno.modificar_estado_luces("GREEN", "RED", "Cambiando a NS.")
                self.tiempo_inicio_verde_NS = time.time()
                self.entorno.coches_esperando_NS = False
                self.entorno.label_coches_ns.config(text=f"Coches: NO", fg="grey")


if __name__ == "__main__":
    root = tk.Tk()
    mi_entorno_gui = EntornoSemaforo(root)
    mi_agente = AgenteSemaforoAvanzado(mi_entorno_gui)
    root.mainloop()
