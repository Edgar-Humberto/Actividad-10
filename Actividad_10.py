import tkinter as tk
from tkinter import ttk, messagebox
from RegistroBD import RegistroBD #importar la clase RegistrosBD

class Formulario(tk.Tk):
    def _init_(self):
        super()._init_()
        self.title("4JLSC-Edgar-10")
        self.geometry("900x520")
        self.resizable(True, True)

        self.HOST = "localhost"
        self.PORT = 3306
        self.USER = "root"
        self.PASSWORD = "1234" 
        self.DATABASE = "POO"

        self.repo = RegistroBD(self.HOST, self.PORT, self.USER, self.PASSWORD,self.DATABASE)
        self.crearControles()
        self.configurarTreeview()
    def crearControles(self):
       frmTop = ttk.Frame(self)
       frmTop.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
       ttk.Label(frmTop, text="Busqueda (Nombre, Apellido o Telefono):" ).pack (side=tk.LEFT)
       self.tbBusqueda = ttk.Entry(frmTop, width=40)
       self.tbBusqueda.pack(side=tk.LEFT, padx=8)

       self.btnBuscar = ttk.Button(frmTop, text="Buscar",command=self.btnBuscarClick)
       self.btnBuscar.pack(side=tk.LEFT, padx=5)
      
       self.btnVerTodos = ttk.Button(frmTop, text="Ver Todos",command=self.cargarRegistros)
       self.btnVerTodos.pack(side=tk.LEFT) 
       frmGrid = ttk.Frame(self)
       frmGrid.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=(0,10))

       self.dgvRegistros = ttk.Treeview(frmGrid, show="headings")
       self.dgvRegistros.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

       vsb = ttk.Scrollbar(frmGrid, orient="vertical",command=self.dgvRegistros.yview)
       hsb = ttk.Scrollbar(frmGrid, orient="horizontal",command=self.dgvRegistros.xview)

       self.dgvRegistros.configure(yscrollcommand=vsb.set,xscrollcommand=hsb.set)
       vsb.pack(side=tk.RIGHT, fill=tk.Y)
       hsb.pack(side=tk.BOTTOM, fill=tk.X)

    def configurarTreeview(self):
       columnas = ["id", "Nombre", "Apellido", "Telefono","Estatura","Edad", "Genero"]
       self.dgvRegistros["columns"] = columnas
       for col in columnas:
           self.dgvRegistros.heading(col, text=col)
           self.dgvRegistros.column(col, width=120, anchor= tk.W)

       self.dgvRegistros.column("Id", width=60, anchor=tk.CENTER)
       self.dgvRegistros["selectmode"] = "browse"

    def limpiarTreeview(self):
       for item in self.dgvRegistros.get_children():
           self.dgvRegistros.delete(item)

    def llenarTreeview(self, filas):

       self.limpiarTreeview()
       for fila in filas:
           valores = (
               fila.get("Id", ""),
               fila.get("Nombre", ""),
               fila.get("Apellido", ""),
               fila.get("Telefono", ""),
               fila.get("Estatura", ""),
               fila.get("Edad", ""),
               fila.get("Genero", "")
           )
           self.dgvRegistros.insert("", tk.END, values=valores)

    def btnBuscarClick(self):
       filtro = self.tbBusqueda.get().strip()
       try:
           if not filtro:
              resultados = self.repo.getRegistro()
           else:
               resultados = self.repo.buscarUsuarios(filtro)
           self.llenarTreeview(resultados)
           if len(resultados) == 0:
               messagebox.showinfo("Sin resultados", "No se encontraron registros con ese criterio.")
       except Exception as ex:
           messagebox.showerror("Error", f"Error en la busqueda: {ex}")

    def cargarRegistros(self):
       try:
           lista = self.repo.getRegistro()
           self.llenarTreeview(lista)
       except Exception as ex:
          messagebox.showerror("Error", f"Error al cargar registros: {ex}" )

if __name__ == "__main__":
    app = Formulario()
    app.mainloop()
