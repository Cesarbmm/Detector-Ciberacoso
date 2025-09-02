import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from transformers import pipeline
import threading
from estilos.styles import Styles

class AnalizadorIA:
    def __init__(self, root, texto_analizar=""):
        self.root = root
        self.texto_analizar = texto_analizar
        self.pipeline_ia = None
        self.cargando = False
        self.placeholder_text = "Escribe o carga un texto para analizar con IA..."

        # Configuración de ventana
        self.window = tk.Toplevel(root)
        self.window.title("Análisis con IA (BETA)")
        self.window.geometry("700x700")
        self.window.resizable(True, True)
        self.window.transient(root)
        self.window.grab_set()
        
        # Aplicar estilos
        self.styles = Styles()
        self.styles.apply_window_style(self.window)
        self.styles.apply_styles()
        # Modelo recomendado para español
        self.modelo = "bgonzalezbustamante/bert-spanish-toxicity"

        self.setup_ui()
        self.center_window()
        threading.Thread(target=self.cargar_modelo, daemon=True).start()
        
    def center_window(self):
        self.window.update_idletasks()  # Asegurarse de que el tamaño del contenido esté actualizado
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def setup_ui(self):
        """Configura la interfaz con estilos personalizados"""
        # Frame principal
        main_frame = ttk.Frame(self.window, style="Custom.TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Título
        title = ttk.Label(
            main_frame, 
            text="Análisis con Inteligencia Artificial", 
            style="Custom.TLabel",
            background=Styles.COLOR_BACKGROUND,
            font=('Helvetica', 14, 'bold')
        )
        title.pack(pady=(0, 15))

        # Frame de texto
        text_frame = ttk.Frame(main_frame, style="Custom.TFrame")
        text_frame.pack(fill=tk.BOTH, expand=True)

        # Área de texto con placeholder
        self.texto_input = tk.Text(
            text_frame, 
            height=4, 
            wrap=tk.WORD,
            font=self.styles.FONT,
            bg=self.styles.COLOR_PRIMARY_LIGHT,
            fg=self.styles.COLOR_TEXT,
            insertbackground=self.styles.COLOR_ACCENT,
            selectbackground=self.styles.COLOR_ACCENT,
            selectforeground=self.styles.COLOR_TEXT,
            relief="flat",
            padx=10,
            pady=10
        )
        self.texto_input.pack(fill=tk.BOTH, expand=False)
        self.texto_input.insert(tk.END, self.placeholder_text)
        self.texto_input.config(fg='grey')
        self.texto_input.bind("<FocusIn>", self.clear_placeholder)
        self.texto_input.bind("<FocusOut>", self.restore_placeholder)

        # Frame de botones
        btn_frame = ttk.Frame(main_frame, style="Custom.TFrame")
        btn_frame.pack(fill=tk.X, pady=10)

        # Botones con estilos
        ttk.Button(
            btn_frame, 
            text="Cargar TXT", 
            command=self.cargar_txt,
            style="Custom.TButton"
        ).pack(side=tk.LEFT, expand=True, padx=5)

        ttk.Button(
            btn_frame, 
            text="Analizar", 
            command=self.iniciar_analisis,
            style="Accent.TButton"
        ).pack(side=tk.LEFT, expand=True, padx=5)

        ttk.Button(
            btn_frame, 
            text="Cerrar", 
            command=self.window.destroy,
            style="Danger.TButton"
        ).pack(side=tk.LEFT, expand=True, padx=5)

        # Barra de progreso
        self.progress = ttk.Progressbar(
            main_frame, 
            mode='indeterminate',
            style="Custom.Horizontal.TProgressbar"
        )

        # Área de resultados
        result_frame = ttk.Frame(main_frame, style="Custom.TFrame")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        ttk.Label(
            result_frame, 
            text="Resultados del Análisis:", 
            style="Custom.TLabel"
        ).pack(anchor=tk.W)

    
        self.resultados = tk.Text(
            result_frame, 
            height=8, 
            wrap=tk.WORD,
            font=self.styles.FONT,
            bg=self.styles.COLOR_PRIMARY_LIGHT,
            fg=self.styles.COLOR_TEXT,
            state=tk.DISABLED,
            padx=10,
            pady=10
        )
        self.resultados.pack(fill=tk.BOTH, expand=False)

        # Configurar tags para resultados
        self.resultados.tag_config("alto", foreground="#ff4444")
        self.resultados.tag_config("medio", foreground="#ff9900")
        self.resultados.tag_config("bajo", foreground="#669900")

        # Etiqueta de estado
        self.estado = ttk.Label(
            main_frame, 
            text="Preparando modelo...", 
            style="Custom.TLabel"
        )
        self.estado.pack(pady=(10, 0))

    def clear_placeholder(self, event):
        """Limpia el texto de placeholder al hacer clic"""
        current_content = self.texto_input.get("1.0", "end-1c")
        if current_content == self.placeholder_text:
            self.texto_input.delete("1.0", tk.END)
            self.texto_input.config(fg=self.styles.COLOR_TEXT)

    def restore_placeholder(self, event):
        """Restaura el placeholder si el campo está vacío"""
        current_content = self.texto_input.get("1.0", "end-1c")
        if not current_content.strip():
            self.texto_input.insert(tk.END, self.placeholder_text)
            self.texto_input.config(fg='grey')

    def cargar_modelo(self):
        self.cargando = True
        try:
            self.actualizar_estado(f"Cargando modelo: {self.modelo}")
            self.pipeline_ia = pipeline("text-classification", model=self.modelo, top_k=None)
            self.actualizar_estado("Modelo cargado. Puede analizar texto.")
        except Exception as e:
            messagebox.showerror(
                "Error crítico", 
                f"No se pudo cargar el modelo.\nVerifica tu conexión a internet.\n{str(e)}",
                parent=self.window
            )
            self.window.destroy()
        finally:
            self.cargando = False

    def cargar_txt(self):
        archivo = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if archivo:
            try:
                with open(archivo, "r", encoding="utf-8") as f:
                    contenido = f.read()
                    self.texto_input.delete(1.0, tk.END)
                    self.texto_input.insert(tk.END, contenido)
                    self.texto_input.config(fg=self.styles.COLOR_TEXT)
            except Exception as e:
                messagebox.showerror(
                    "Error", 
                    f"No se pudo leer el archivo: {str(e)}",
                    parent=self.window
                )

    def iniciar_analisis(self):
        if self.cargando:
            messagebox.showwarning(
                "Espere", 
                "El modelo aún se está cargando.",
                parent=self.window
            )
            return

        texto = self.texto_input.get("1.0", tk.END).strip()
        if not texto or texto == self.placeholder_text:
            messagebox.showwarning(
                "Advertencia", 
                "Ingrese o cargue un texto para analizar.",
                parent=self.window
            )
            return

        self.progress.pack(fill=tk.X)
        self.progress.start()
        self.actualizar_estado("Analizando texto...")

        threading.Thread(target=self.analizar_texto, args=(texto,), daemon=True).start()

    def analizar_texto(self, texto):
        try:
            resultado = self.pipeline_ia(texto)
            self.mostrar_resultados(resultado)
        except Exception as e:
            messagebox.showerror(
                "Error", 
                f"No se pudo analizar el texto: {str(e)}",
                parent=self.window
            )
        finally:
            self.progress.stop()
            self.progress.pack_forget()

    def mostrar_resultados(self, resultado):
        self.resultados.config(state=tk.NORMAL)
        self.resultados.delete(1.0, tk.END)

        for item in resultado[0]:  # porque top_k=None retorna lista de dicts
            label = item["label"]
            score = item["score"] * 100
            
            # Determinar nivel de riesgo y tag
            if score > 85:
                nivel = "ALTO RIESGO"
                tag = "alto"
            elif score > 60:
                nivel = "RIESGO MODERADO"
                tag = "medio"
            else:
                nivel = "BAJO RIESGO"
                tag = "bajo"

            texto_resultado = (
                f"● {label.upper()}:\n"
                f"   - Confianza: {score:.2f}%\n"
                f"   - Nivel: {nivel}\n\n"
            )
            
            self.resultados.insert(tk.END, texto_resultado, tag)

        self.resultados.config(state=tk.DISABLED)
        self.actualizar_estado("Análisis completado.")

    def actualizar_estado(self, mensaje):
        self.estado.config(text=mensaje)
        self.window.update_idletasks()
        

