from email import header
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import time
import os
import json
import csv
from datetime import datetime
from algoritmos.kmp import find_kmp
from algoritmos.boyer_moore import find_boyer_moore
from estilos.styles import Styles, get_resource_path
from estilos.splash import SplashScreen
from ia.AnalizadorIA import AnalizadorIA


class CyberbullyingDetectorApp:
    def __init__(self, root):
        self.root = root
        self.styles = Styles()
        self.styles.apply_window_style(root)
        self.styles.apply_styles()
        
        self.patrones = self.cargar_patrones()
        self.texto_analizado = ""
        self.resultados = []
        
        self.filename_t = None # Inicializar variable para el nombre del archivo cargado
        self.filename_g = None # Inicializar variable para el nombre del archivo cargado
        
        
        
        self.setup_ui()
        self.center_window()
        self.root.iconbitmap(self.styles.ICON_PATH)  # Establecer icono de la ventana
        self.root.protocol("WM_DELETE_WINDOW", self.root.quit)

            
    def center_window(self):
        self.root.update_idletasks()  # Asegurarse de que el tamaño del contenido esté actualizado
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    
    def cargar_patrones(self):
        """Carga los patrones desde el archivo JSON"""
        try:
            patrones_path = get_resource_path(os.path.join("patrones", "patrones.json"))
            with open(patrones_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar patrones.json: {str(e)}")
            return []
    
    def setup_ui(self):
        """Configura la interfaz gráfica"""
        self.root.title("Detector de Ciberacoso Escolar")
        self.root.state('zoomed')  

        # Frame principal
        main_frame = ttk.Frame(self.root, style="Custom.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Título
        title_label = ttk.Label(
            main_frame, 
            text="Sistema de Detección Temprana de Ciberacoso", 
            style="Custom.TLabel",
            background=Styles.COLOR_BACKGROUND,
            font=self.styles.FONT_LARGE
        )
        title_label.pack(pady=(0, 5))

        # Logo centrado
        try:
            logo = tk.PhotoImage(file=self.styles.LOGO_PATH2)
            logo = logo.subsample(4, 4)
            logo_label = ttk.Label(main_frame, image=logo, style="Custom.TLabel", background= Styles.COLOR_BACKGROUND)
            logo_label.image = logo
            logo_label.pack(pady=(0, 10))
        except Exception as e:
            print(f"Error al cargar logo: {e}")

        # Frame superior para controles
        top_frame = ttk.Frame(main_frame, style="Custom.TFrame")
        top_frame.pack(fill=tk.X, pady=5)

        # Barra de progreso/indicador de riesgo
        self.risk_frame = ttk.Frame(top_frame, style="Custom.TFrame")
        self.risk_frame.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)

        self.risk_label = ttk.Label(
            self.risk_frame, 
            text="Nivel de Riesgo:",
            font=Styles.FONT, 
            style="Custom.TLabel"
        )
        self.risk_label.pack(side=tk.LEFT, padx=5)

        self.risk_meter = ttk.Progressbar(
            self.risk_frame, 
            orient='horizontal', 
            mode='determinate',
            length=200,
            style="Risk.Horizontal.TProgressbar"
        )
        self.risk_meter.pack(side=tk.LEFT, expand=True, fill=tk.X)
        self.risk_meter['value'] = 0

        self.risk_text = ttk.Label(
            self.risk_frame, 
            text="Sin analizar", 
            style="Custom.TLabel"
        )
        self.risk_text.pack(side=tk.LEFT, padx=10)

        # Frame para botones de acción superior
        action_frame = ttk.Frame(top_frame, style="Custom.TFrame")
        action_frame.pack(side=tk.RIGHT, padx=5)

        # Botón Cargar Mensaje
        load_btn = ttk.Button(
            action_frame,
            text="Cargar Mensaje",
            style="Custom.TButton",
            command=self.cargar_archivo
        )
        load_btn.pack(side=tk.LEFT, padx=2)
        
        self.file_label = ttk.Label(
            action_frame,
            text="Archivo Cargado: Ninguno",
            style="Custom.TLabel"
        )
        self.file_label.pack(side=tk.LEFT, padx=5)

        # Botón de acción de Guardar y Analizar tras escribir un mensaje
        action_btn = ttk.Button(
            action_frame,
            text="Guardar y Analizar",
            style="Custom.TButton",
            command=self.guardar_y_analizar
        )
        action_btn.pack(side=tk.LEFT, padx=2)
        
        # Área de texto para mensajes mas pequeña
        self.text_display = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            font=self.styles.FONT_ITALIC_BOLD,
            bg=self.styles.COLOR_PRIMARY_DARK,
            fg=self.styles.COLOR_TEXT,
            insertbackground=self.styles.COLOR_ACCENT,
            selectbackground=self.styles.COLOR_ACCENT,
            selectforeground=self.styles.COLOR_TEXT,
            relief="flat",
            borderwidth=0,
            height=10,  # Altura del área de texto
            width=20,  # Ancho del área de texto
            padx=10,
            pady=1
        )
        self.text_display.pack(fill=tk.BOTH, expand=False, pady=1)
        self.configurar_tags_resaltado()
        
        # Configurar placeholder
        self.placeholder_text = "Si deseas escribir un mensaje propio, escribe tu mensaje aquí y luego haz clic en 'Guardar y Analizar'."
        self.text_display.insert(tk.END, self.placeholder_text)
        #self.text_display.config(fg='grey')  # Color diferenciado para placeholder

        # Bindings para manejar el placeholder
        self.text_display.bind("<FocusIn>", self.clear_placeholder)
        self.text_display.bind("<FocusOut>", self.restore_placeholder_if_empty)
        
    
        # Frame inferior para botones
        footer_frame = ttk.Frame(main_frame, style="Custom.TFrame")
        footer_frame.pack(fill=tk.X, pady=2)

        # Botón Limpiar (rojo)
        clear_btn = ttk.Button(
            footer_frame,
            text="Limpiar Todo",
            style="Danger.TButton",
            command=self.limpiar
        )
        clear_btn.pack(side=tk.LEFT, expand=True, padx=10)

        # Botón Analizar (grande y destacado)
        analyze_btn = ttk.Button(
            footer_frame,
            text="ANALIZAR",
            style="Custom.TButton",
            command=self.analizar_mensaje
        )
        analyze_btn.pack(side=tk.LEFT, expand=True, padx=10)

        # Botón Exportar (verde)
        export_btn = ttk.Button(
            footer_frame,
            text="Exportar CSV",
            style="Success.TButton",
            command=self.exportar_resultados
        )
        export_btn.pack(side=tk.LEFT, expand=True, padx=10)
        
        # Boton de ia(beta)
        ia_btn = ttk.Button(
            footer_frame,
            text="Análisis con IA (BETA)",
            style="Accent.TButton",
            command=self.abrir_analizador_ia
        )
        ia_btn.pack(side=tk.RIGHT, expand=True, padx=10)

    
    def abrir_analizador_ia(self):
        """Abrir el analizador de IA con el texto actual"""
        texto = self.text_display.get("1.0", tk.END).strip()
        AnalizadorIA(self.root, texto)
    
    def guardar_y_analizar(self):
        """Guarda el mensaje solo si es válido (no vacío y no el placeholder)"""
        mensaje = self.text_display.get("1.0", tk.END).strip()
        
        # Validación estricta
        if not mensaje or mensaje == self.placeholder_text:
            messagebox.showwarning(
                "Mensaje no válido",
                "Debes escribir un mensaje original antes de guardar.\n\n"
                "No puedes guardar el texto de ejemplo o un mensaje vacío.",
                
                parent=self.root
            )
            # Opcional: Dar foco al área de texto
            self.text_display.focus_set()
            return

        try:
            # Guardar y analizar
            self.guardar_mensaje(mensaje)
            self.texto_analizado = mensaje
            self.analizar_mensaje()

            # Feedback visual
            self.text_display.insert(tk.END, "\n\n✓ Mensaje guardado y analizado")
            self.text_display.see(tk.END)

        except Exception as e:
            messagebox.showerror(
                "Error al guardar",
                f"No se pudo guardar el mensaje:\n{str(e)}"
            )


    def clear_placeholder(self, event):
           """Limpia el texto de placeholder al hacer clic"""
           if self.text_display.get("1.0", "end-1c") == self.placeholder_text:
               self.text_display.delete("1.0", tk.END)


    def restore_placeholder_if_empty(self, event):
        """Vuelve a mostrar el placeholder si el campo queda vacío"""
        current_content = self.text_display.get("1.0", "end-1c")
        if not current_content.strip():
            self.text_display.delete("1.0", tk.END)
            self.text_display.insert(tk.END, self.placeholder_text)
            #self.text_display.config(fg='grey')
            
    def configurar_tags_resaltado(self):
        """Configura los tags para resaltar texto según nivel de alerta"""
        # Nivel 1 (Bajo)
        self.text_display.tag_config("nivel1", 
                                   background="#FFEB3B",  # Amarillo
                                   foreground="#212121")  # Texto oscuro
        
        # Nivel 2 (Medio)
        self.text_display.tag_config("nivel2", 
                                   background="#FF9800",  # Naranja
                                   foreground="#FFFFFF")  # Texto blanco
        
        # Nivel 3 (Alto)
        self.text_display.tag_config("nivel3", 
                                   background="#F44336",  # Rojo
                                   foreground="#FFFFFF")  # Texto blanco
        
        # Nivel 4 (Muy alto)
        self.text_display.tag_config("nivel4", 
                                   background="#D32F2F",  # Rojo oscuro
                                   foreground="#FFFFFF",
                                   underline=True)  # Texto blanco
        
        # Nivel 5 (Crítico)
        self.text_display.tag_config("nivel5", 
                                   background="#B71C1C",  # Rojo muy oscuro
                                   foreground="#FFFFFF",
                                   underline=True,
                                   font=(self.styles.FONT_FAMILY, 11, "bold"))  # Texto blanco en negrita
        
             
    def limpiar(self):
        """Limpia completamente la interfaz y restablece todos los indicadores y variables"""
        # Limpiar el área de texto y sus formatos
        self.text_display.config(state=tk.NORMAL)  # Asegurar que el texto sea editable
        self.text_display.delete(1.0, tk.END)

        # Eliminar todos los tags de resaltado
        for tag in self.text_display.tag_names():
            self.text_display.tag_remove(tag, "1.0", "end")

        # Restaurar el placeholder
        self.text_display.insert(tk.END, self.placeholder_text)
        #self.text_display.config(fg='grey')  # Color diferenciado para placeholder

        # Restablecer indicadores de riesgo
        self.risk_meter['value'] = 0
        self.risk_text.config(text="Sin analizar", 
                             foreground='black', 
                             font=('Helvetica', 10, 'normal'))

        # Restablecer estilo de la barra de progreso
        style = ttk.Style()
        style.configure("Risk.Horizontal.TProgressbar",
                       background=self.styles.COLOR_ACCENT,
                       troughcolor='#E0E0E0')

        # Restablecer etiqueta de archivo
        self.file_label.config(text="No se ha cargado ningún archivo")

        # Limpiar variables internas
        self.texto_analizado = ""
        self.resultados = []
        self.filename_t = None
        self.filename_g = None

        # Forzar actualización de la interfaz
        self.root.update_idletasks()
        
    # metodo para escribir un mensaje
    def escribir_mensaje(self, mensaje):
        """Escribe un mensaje en el área de texto"""
        self.text_display.insert(tk.END, mensaje)
    # metodo para cargar un archivo de texto
    # Abre un diálogo para seleccionar un archivo de texto y lo carga en el área de
    # texto, además de copiarlo a una carpeta específica
    
    def guardar_mensaje(self, mensaje):
        """Guarda un mensaje en un archivo de texto en la carpeta mensajes"""
        if not mensaje.strip():
            messagebox.showwarning("Advertencia", "El mensaje está vacío. No se guardará.")
            return
        
        # Crear carpeta mensajes si no existe
        os.makedirs("mensajes", exist_ok=True)
        
        # Generar nombre de archivo con fecha y hora
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename_g = f"mensajes/Mensaje_ingresado_{timestamp}.txt"


        # Guardar en la carpeta mensaje
        
        try:
            with open(filename_g, 'w', encoding='utf-8') as file:
                file.write(mensaje)
            messagebox.showinfo("Éxito", f"Mensaje guardado correctamente en:\n{filename_g}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el mensaje: {str(e)}")
    
    
    def cargar_archivo(self):
        """Abre un diálogo para cargar un archivo de texto"""
        filepath = filedialog.askopenfilename(
            title="Seleccionar archivo de mensaje",
            filetypes=(("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*"))
        )

        if filepath:
            try:
                # Crear carpeta mensajes si no existe
                os.makedirs("mensajes", exist_ok=True)

                # Copiar archivo a carpeta mensajes
                self.filename_t = os.path.basename(filepath)
                dest_path = os.path.join("mensajes", self.filename_t)

                with open(filepath, 'r', encoding='utf-8') as orig_file:
                    contenido = orig_file.read()

                with open(dest_path, 'w', encoding='utf-8') as new_file:
                    new_file.write(contenido)

                # Actualizar la etiqueta de archivo cargado
                self.file_label.config(text=f"Archivo cargado: {self.filename_t}")
                self.texto_analizado = contenido
                self.text_display.delete(1.0, tk.END)
                self.text_display.insert(tk.END, contenido)

                # Resetear indicadores
                self.risk_meter['value'] = 0
                self.risk_text.config(text="Sin analizar")

                

            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar el archivo: {str(e)}")

    def analizar_mensaje(self):
        """Analiza el mensaje cargado en busca de patrones de ciberacoso"""
        if not self.texto_analizado:
            messagebox.showwarning("Advertencia", "No hay ningún mensaje cargado para analizar")
            return
        
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(tk.END, self.texto_analizado)
        self.resultados = []
        
        max_severity = 0
        total_matches = 0
        
        for patron in self.patrones:
            # Medir tiempo de ejecución de ambos algoritmos
            start_time = time.time()
            kmp_matches = find_kmp(self.texto_analizado, patron['patron'], case_sensitive=False)
            bm_matches = find_boyer_moore(self.texto_analizado, patron['patron'], case_sensitive=False)
            end_time = time.time()
            tiempo_ejecucion = round((end_time - start_time) * 1000, 2)  # Tiempo en milisegundos
            
            # Buscar variantes del patrón
            for variante in patron.get('variantes', []):
                start_var_time = time.time()
                kmp_matches += find_kmp(self.texto_analizado, variante, case_sensitive=False)
                bm_matches += find_boyer_moore(self.texto_analizado, variante, case_sensitive=False)
                end_var_time = time.time()
                tiempo_ejecucion += round((end_var_time - start_var_time) * 1000, 2)
            
            # Combinar resultados sin duplicados
            all_matches = list(set(kmp_matches + bm_matches))
            
            if all_matches:
                total_matches += len(all_matches)
                if patron['nivel_alerta'] > max_severity:
                    max_severity = patron['nivel_alerta']
                
                # Resaltar coincidencias en el texto
                tag_name = f"nivel{patron['nivel_alerta']}"
                for start, end in all_matches:
                    self.text_display.tag_add(tag_name, f"1.0+{start}c", f"1.0+{end+1}c")
                    
                    # Guardar resultados para el CSV
                    self.resultados.append({
                        "texto": self.texto_analizado[start:end+1],
                        "patron": patron['patron'],
                        "detectado": "Si",
                        "posicion": start,
                        "algoritmo": "KMP" if (start, end) in kmp_matches else "Boyer-Moore",
                        "comentario": f"Detectado como {patron['categoria']}" + (" con variante(s): " + ", ".join(patron.get('variantes', [])) if patron.get('variantes') else ""),
                        "nivel_alerta": patron['nivel_alerta'],
                        "tiempo_ejecucion": tiempo_ejecucion
                    })
        
    # Actualizar indicador de riesgo
        self.risk_meter['value'] = 0
        self.risk_text.config(text="Analizando...")
        self.root.update()  # Actualizar la interfaz inmediatamente

        if total_matches > 0:
            # Mostrar resumen en el área de texto
            self.text_display.insert(tk.END, f"\n\nRESUMEN DE ANÁLISIS:\n")
            self.text_display.insert(tk.END, f"• Total patrones detectados: {total_matches}\n")
            self.text_display.insert(tk.END, f"• Máximo nivel de alerta: {max_severity}/5\n")
            # Mostrar los patrones detectados
            self.text_display.insert(tk.END, "• Patrones detectados:\n")
            for resultado in self.resultados:
                self.text_display.insert(tk.END, f"  - {resultado['patron']} (Nivel {resultado['nivel_alerta']})\n")
                self.text_display.insert(tk.END, f"    Posición: {resultado['posicion']}, Algoritmo: {resultado['algoritmo']}\n")
                #tiempo de ejecución del algoritmo
                if 'tiempo_ejecucion' in resultado:
                    self.text_display.insert(tk.END, f"    Tiempo de ejecución: {resultado['tiempo_ejecucion']} ms\n")
                else:
                    self.text_display.insert(tk.END, f"    Tiempo de ejecución: Desconocido\n")
                    
                self.text_display.insert(tk.END, f"    Comentario: {resultado['comentario']}\n")
                     

            # Configurar la barra de progreso
            self.risk_meter['maximum'] = 100  # Porcentaje completo
            risk_percentage = (max_severity / 5) * 100

            # Definir colores y textos según nivel de riesgo
            risk_colors = {
                1: ("#4CAF50", "Bajo"),          # Verde
                2: ("#8BC34A", "Moderado"),       # Verde claro
                3: ("#FFC107", "Alto"),          # Amarillo
                4: ("#FF9800", "Muy Alto"),      # Naranja
                5: ("#F44336", "Crítico")        # Rojo
            }

            color, texto = risk_colors.get(max_severity, ("#9E9E9E", "Desconocido"))

            # Configurar estilo dinámico
            style = ttk.Style()
            style.configure("Risk.Horizontal.TProgressbar",
                           thickness=30,
                           troughcolor='#E0E0E0',
                           background=color,
                           lightcolor=color,
                           darkcolor=color,
                           bordercolor='#BDBDBD')

            # Aplicar cambios visuales
            self.risk_meter.configure(style="Risk.Horizontal.TProgressbar")
            self.risk_meter['value'] = risk_percentage
            self.risk_text.config(text=f"Nivel {max_severity}/5 - {texto} ({total_matches} patrones)",
                        font=('Helvetica', 10, 'bold'))
    
            # Cambiar color del texto según fondo
            text_color = "#FFFFFF" if max_severity >= 3 else "#000000"
            self.risk_text.config(foreground=text_color)
            
        else:
            # Caso sin coincidencias
            self.risk_meter['value'] = 0
            self.risk_text.config(text="Sin patrones detectados", foreground="#00FF00")
                       
            self.text_display.insert(tk.END, f"\n\nRESUMEN DE ANÁLISIS:\n")           
            self.text_display.insert(tk.END," ❌ Ningún patrón coincidente fue encontrado en nuestra base de datos.\n")
            
            
            # Añadir entrada para el CSV
            self.resultados.append({
                "texto": self.texto_analizado,
                "patron": "Ninguno",
                "detectado": "No",
                "posicion": "-",
                "algoritmo": "-",
                "comentario": "No se encontraron patrones de ciberacoso",
                "nivel_alerta": 0
            })
    
        
    def exportar_resultados(self):
        """Exporta los resultados del análisis a un archivo CSV"""
        if not self.resultados:
            messagebox.showwarning("Advertencia", "No hay resultados para exportar. Analice un mensaje primero.")
            return
        
        # Crear carpeta resultados si no existe
        os.makedirs("resultados", exist_ok=True)
        
        # Generar nombre de archivo con fecha y hora
        # Nombrar el archivo con su nombre y fecha
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Usar un nombre más descriptivo
        #filename = f"resultados_ciberacoso_{getattr(self, 'filename_t')}_{timestamp}.csv" 
        
        #filename = f"resultados_ciberacoso_{getattr(self,'filename_g')}_{timestamp}.csv"
        
        if hasattr(self, 'filename_t'):
            base_name = getattr(self, 'filename_t')
        elif hasattr(self, 'filename_g'):
            base_name = getattr(self, 'filename_g')
        else:
            base_name = 'sin_nombre'

        filename = f"resultados_ciberacoso_{base_name}_{timestamp}.csv"
        # Optimizar el tamaño de las columnas para la correcta visualización
        # Escribir encabezados con negrita.
        # Definir anchos de columna para el CSV
                
        column_widths = {
            "ID del mensaje": 10,
            "Mensaje de Entrada": 100,  # Ajustar según el contenido
            "Comentario o Error": 300,
            "Patron Buscado": 200,
            "¿Detectado?": 15,
            "Posicion(es)": 20,
            "Algoritmo Usado": 200,
            "Nivel de Alerta": 20
        }

       
        # Crear el archivo CSV
        # Guardar los resultados correctamente en la carpeta resultados
        filename = os.path.join("resultados", filename)
        
            
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                # configurar el escritor CSV
                writer = csv.writer(csvfile, delimiter=',', quotechar='"', 
                              quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
                
                fieldnames = [
                    "ID del mensaje",
                    "Mensaje de Entrada", 
                    "Patrones Buscados", 
                    "Comentario o Error",
                    "¿Detectado?", 
                    "Posicion(es)", 
                    "Algoritmo Usado", 
                    "Nivel de Alerta"
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                
                for resultado in self.resultados:
                    
                    writer.writerow({
                        "ID del mensaje": base_name, #filename.split('_')[3] if hasattr(self, 'base_name') else "Desconocido", 
                        "Mensaje de Entrada": resultado["texto"],
                        "Patrones Buscados": resultado["patron"],
                        "Comentario o Error": resultado["comentario"],
                        "¿Detectado?": resultado["detectado"],
                        "Posicion(es)": resultado["posicion"],
                        "Algoritmo Usado": resultado["algoritmo"],
                        "Nivel de Alerta": resultado["nivel_alerta"]
                    })
            
            messagebox.showinfo("Exito", f"Resultados exportados correctamente a:\n{filename}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar los resultados: {str(e)}")
        


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Ocultar la ventana principal
    splash = SplashScreen(root, on_complete=lambda: CyberbullyingDetectorApp(root))
    root.mainloop()