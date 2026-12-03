import tkinter as tk
from tkinter import ttk, messagebox


# ==========================================
# CLASE 1: CIUDADANO
# ==========================================

class Ciudadano:
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    def registrar_reporte(self, reporte):
        reporte.ciudadano = self

    def mostrar_informacion(self):
        return f"{self.nombre} - {self.documento}"


# ==========================================
# CLASE 2: REPORTE
# ==========================================

class Reporte:
    def __init__(self, id_reporte, tipo_problema,
                 ubicacion, descripcion):
        self.id_reporte = id_reporte
        self.tipo_problema = tipo_problema
        self.ubicacion = ubicacion
        self.descripcion = descripcion
        self.estado = "Pendiente"
        self.ciudadano = None

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

    def mostrar_reporte(self):
        nombre_ciudadano = (
            self.ciudadano.nombre
            if self.ciudadano else "Sin ciudadano"
        )

        return (
            f"Reporte #{self.id_reporte} | "
            f"{self.tipo_problema} | "
            f"{self.ubicacion} | "
            f"{self.estado} | "
            f"{nombre_ciudadano}"
        )


# ==========================================
# CLASE 3: GESTOR DE REPORTES
# ==========================================

class GestorReportes:
    def __init__(self):
        self.lista_reportes = []

    def agregar_reporte(self, reporte):
        self.lista_reportes.append(reporte)

    def listar_reportes(self):
        return self.lista_reportes

    def buscar_reporte(self, id_reporte):
        for reporte in self.lista_reportes:
            if reporte.id_reporte == id_reporte:
                return reporte
        return None


# ==========================================
# INTERFAZ GRAFICA
# ==========================================

class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Ocaña Reporta")
        self.ventana.geometry("1050x650")
        self.ventana.configure(bg="#f1f5f9")

        self.gestor = GestorReportes()
        self.contador = 1

        self.crear_interfaz()
        self.crear_datos_prueba()

    def crear_interfaz(self):

        encabezado = tk.Frame(
            self.ventana,
            bg="#172554",
            height=100
        )
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        tk.Label(
            encabezado,
            text="OCAÑA REPORTA",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#172554"
        ).pack(pady=(18, 0))

        tk.Label(
            encabezado,
            text="Sistema de gestión de problemas comunitarios",
            font=("Arial", 11),
            fg="#cbd5e1",
            bg="#172554"
        ).pack()

        contenido = tk.Frame(
            self.ventana,
            bg="#f1f5f9",
            padx=20,
            pady=15
        )
        contenido.pack(fill="both", expand=True)

        # Formulario
        formulario = tk.LabelFrame(
            contenido,
            text="Registrar nuevo reporte",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=15,
            pady=10
        )
        formulario.pack(fill="x", pady=(0, 15))

        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        tk.Label(
            formulario,
            text="Nombre del ciudadano:",
            bg="white"
        ).grid(row=0, column=0, sticky="w", pady=5)

        self.nombre = tk.Entry(formulario, width=30)
        self.nombre.grid(row=0, column=1, sticky="ew", padx=5)

        tk.Label(
            formulario,
            text="Documento:",
            bg="white"
        ).grid(row=0, column=2, sticky="w", padx=5)

        self.documento = tk.Entry(formulario)
        self.documento.grid(row=0, column=3, sticky="ew", padx=5)

        tk.Label(
            formulario,
            text="Tipo de problema:",
            bg="white"
        ).grid(row=1, column=0, sticky="w", pady=5)

        self.tipo = ttk.Combobox(
            formulario,
            values=[
                "Hueco en la vía",
                "Alumbrado público",
                "Acumulación de basura",
                "Daño en parque",
                "Otro problema"
            ],
            state="readonly"
        )
        self.tipo.grid(row=1, column=1, sticky="ew", padx=5)
        self.tipo.set("Seleccione un problema")

        tk.Label(
            formulario,
            text="Ubicación:",
            bg="white"
        ).grid(row=1, column=2, sticky="w", padx=5)

        self.ubicacion = tk.Entry(formulario)
        self.ubicacion.grid(row=1, column=3, sticky="ew", padx=5)

        tk.Label(
            formulario,
            text="Descripción:",
            bg="white"
        ).grid(row=2, column=0, sticky="w", pady=5)

        self.descripcion = tk.Entry(formulario)
        self.descripcion.grid(
            row=2,
            column=1,
            columnspan=3,
            sticky="ew",
            padx=5
        )

        boton_registrar = tk.Button(
            formulario,
            text="Registrar reporte",
            command=self.registrar,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=6
        )
        boton_registrar.grid(
            row=3,
            column=0,
            columnspan=4,
            pady=12
        )

        # Estadisticas
        estadisticas = tk.Frame(
            contenido,
            bg="#f1f5f9"
        )
        estadisticas.pack(fill="x", pady=(0, 12))

        self.total_label = tk.Label(
            estadisticas,
            text="Total de reportes: 0",
            font=("Arial", 12, "bold"),
            bg="#dbeafe",
            fg="#1e40af",
            padx=15,
            pady=10
        )
        self.total_label.pack(side="left")

        self.pendientes_label = tk.Label(
            estadisticas,
            text="Pendientes: 0",
            font=("Arial", 12, "bold"),
            bg="#fef3c7",
            fg="#92400e",
            padx=15,
            pady=10
        )
        self.pendientes_label.pack(side="left", padx=10)

        # Tabla de reportes
        tabla_frame = tk.LabelFrame(
            contenido,
            text="Reportes de la comunidad",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        tabla_frame.pack(fill="both", expand=True)

        columnas = (
            "ID", "Ciudadano", "Problema",
            "Ubicación", "Estado"
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings"
        )

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=columna
            )
            self.tabla.column(
                columna,
                width=150,
                anchor="center"
            )

        self.tabla.pack(fill="both", expand=True)

        # Botones inferiores
        botones = tk.Frame(
            contenido,
            bg="#f1f5f9"
        )
        botones.pack(fill="x", pady=10)

        tk.Button(
            botones,
            text="Marcar como solucionado",
            command=self.solucionar,
            bg="#16a34a",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=7
        ).pack(side="left")

        tk.Button(
            botones,
            text="Actualizar tabla",
            command=self.actualizar_tabla,
            bg="#475569",
            fg="white",
            padx=10,
            pady=7
        ).pack(side="left", padx=10)

    # ==========================================
    # REGISTRAR REPORTE
    # ==========================================

    def registrar(self):

        nombre = self.nombre.get().strip()
        documento = self.documento.get().strip()
        tipo = self.tipo.get()
        ubicacion = self.ubicacion.get().strip()
        descripcion = self.descripcion.get().strip()

        if not nombre or not documento or not ubicacion or not descripcion:
            messagebox.showwarning(
                "Campos incompletos",
                "Por favor complete todos los campos."
            )
            return

        if tipo == "Seleccione un problema":
            messagebox.showwarning(
                "Problema no seleccionado",
                "Seleccione el tipo de problema."
            )
            return

        ciudadano = Ciudadano(nombre, documento)

        reporte = Reporte(
            self.contador,
            tipo,
            ubicacion,
            descripcion
        )

        ciudadano.registrar_reporte(reporte)
        self.gestor.agregar_reporte(reporte)

        self.contador += 1

        self.actualizar_tabla()
        self.limpiar_formulario()

        messagebox.showinfo(
            "Registro exitoso",
            "El reporte fue registrado correctamente."
        )

    # ==========================================
    # ACTUALIZAR TABLA
    # ==========================================

    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        reportes = self.gestor.listar_reportes()

        for reporte in reportes:
            nombre = (
                reporte.ciudadano.nombre
                if reporte.ciudadano else "Sin ciudadano"
            )

            self.tabla.insert(
                "",
                "end",
                values=(
                    reporte.id_reporte,
                    nombre,
                    reporte.tipo_problema,
                    reporte.ubicacion,
                    reporte.estado
                )
            )

        total = len(reportes)

        pendientes = sum(
            1 for reporte in reportes
            if reporte.estado == "Pendiente"
        )

        self.total_label.config(
            text=f"Total de reportes: {total}"
        )

        self.pendientes_label.config(
            text=f"Pendientes: {pendientes}"
        )

    # ==========================================
    # SOLUCIONAR REPORTE
    # ==========================================

    def solucionar(self):

        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Selección requerida",
                "Seleccione un reporte de la tabla."
            )
            return

        valores = self.tabla.item(
            seleccion[0],
            "values"
        )

        id_reporte = int(valores[0])

        reporte = self.gestor.buscar_reporte(id_reporte)

        if reporte:
            reporte.cambiar_estado("Solucionado")
            self.actualizar_tabla()

            messagebox.showinfo(
                "Reporte actualizado",
                "El reporte ahora aparece como solucionado."
            )

    # ==========================================
    # LIMPIAR FORMULARIO
    # ==========================================

    def limpiar_formulario(self):

        self.nombre.delete(0, tk.END)
        self.documento.delete(0, tk.END)
        self.tipo.set("Seleccione un problema")
        self.ubicacion.delete(0, tk.END)
        self.descripcion.delete(0, tk.END)

    # ==========================================
    # DATOS DE PRUEBA
    # ==========================================

    def crear_datos_prueba(self):

        ciudadano1 = Ciudadano(
            "Carlos Ramirez",
            "1001"
        )

        reporte1 = Reporte(
            self.contador,
            "Hueco en la vía",
            "Barrio La Primavera",
            "Daño en la vía principal"
        )

        ciudadano1.registrar_reporte(reporte1)
        self.gestor.agregar_reporte(reporte1)
        self.contador += 1

        ciudadano2 = Ciudadano(
            "Maria Lopez",
            "1002"
        )

        reporte2 = Reporte(
            self.contador,
            "Alumbrado público",
            "Barrio El Carmen",
            "Luminaria apagada"
        )

        ciudadano2.registrar_reporte(reporte2)
        self.gestor.agregar_reporte(reporte2)
        self.contador += 1

        self.actualizar_tabla()


# ==========================================
# EJECUTAR APLICACION
# ==========================================

if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = Aplicacion(ventana)
    ventana.mainloop()