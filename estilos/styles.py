import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import os
import sys
from PIL import Image, ImageTk
from typing import Dict, Tuple


def get_resource_path(relative_path):
    """Obtiene la ruta absoluta para recursos, funciona para desarrollo y para PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tipwindow = None
        widget.bind("<Enter>", self.show_tip)
        widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        if self.tipwindow or not self.text:
            return
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 20
        y += self.widget.winfo_rooty() + 20
        self.tipwindow = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            tw, text=self.text, justify="left",
            background="#ffffe0", relief="solid", borderwidth=1,
            font=("Segoe UI", 9)
        )
        label.pack(ipadx=5, ipady=2)

    def hide_tip(self, event=None):
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None

class Styles:
    # Rutas de recursos
    LOGO_PATH = get_resource_path(os.path.join("estilos", "Logo.png"))
    LOGO_PATH2 = get_resource_path(os.path.join("estilos", "Logo2.png"))    
    ICON_PATH = get_resource_path(os.path.join("estilos", "icon.ico"))
    
    # Paleta de colores principal
    COLOR_PRIMARY = "#3A2A4A"          # Morado oscuro
    COLOR_PRIMARY_LIGHT = "#4A3A5A"    # Morado medio
    COLOR_PRIMARY_DARK = "#2A1A3A"     # Morado muy oscuro
    #Color importante
    COLOR_IMPORTANT = "#A11896"        # Rosa brillante
    
    COLOR_SECONDARY = "#5A3A4A"        # Rosa oscuro
    COLOR_SECONDARY_LIGHT = "#7A5C6A"  # Rosa medio
    COLOR_SECONDARY_DARK = "#3A1A2A"   # Rosa muy oscuro
    
    COLOR_ACCENT = "#AB6ACC"           # Lavanda brillante
    COLOR_ACCENT_LIGHT = "#CB8EF3"     # Lavanda claro
    COLOR_ACCENT_DARK = "#B366CC"      # Lavanda oscuro
    
    
    
    COLOR_BACKGROUND = "#1A121A"       # Fondo morado oscuro
    COLOR_TEXT = "#FFFFFF"             # Texto blanco rosado
    COLOR_TEXT_LIGHT = "#B0A0B0"       # Texto gris claro
    
    COLOR_BORDER = "#504050"           # Bordes morados
    
    # Colores para niveles de alerta de ciberacoso
    COLOR_SUCCESS = "#00FF6A"          # Verde brillante
    COLOR_ERROR = "#FF3D00"            # Rojo brillante
    COLOR_WARNING = "#FFAB00"          # Amarillo brillante
    COLOR_INFO = "#00B0FF"             # Azul brillante
    
    # Fuentes
    FONT_FAMILY = "Poppins"           # Fuente más legible
    FONT = (FONT_FAMILY, 11)
    FONT_BOLD = (FONT_FAMILY, 11, "bold")
    FONT_ITALIC_BOLD = (FONT_FAMILY, 12, "bold italic")
    FONT_LARGE = (FONT_FAMILY, 18, "bold")
    FONT_SMALL = (FONT_FAMILY, 10)
    FONT_ITALIC = (FONT_FAMILY, 11, "italic")
    
    # Espaciado y alineación
    PADDING = 12
    PADDING_SMALL = 6
    PADDING_LARGE = 18
    ALIGNMENT_CENTER = "center"
    
    # Bordes
    BORDER_RADIUS = 8
    BORDER_WIDTH = 2
    
    # Estilos específicos para patrones de ciberacoso
    ESTILOS_PATRONES: Dict[str, Dict[str, str]] = {
        "insulto": {
            "color_fondo": COLOR_ERROR,
            "color_texto": COLOR_TEXT,
            "estilo_texto": "bold"
        },
        "amenaza": {
            "color_fondo": COLOR_ERROR,
            "color_texto": COLOR_TEXT,
            "estilo_texto": "bold underline"
        },
        "exclusion": {
            "color_fondo": COLOR_WARNING,
            "color_texto": COLOR_TEXT,
            "estilo_texto": "italic"
        },
        "burlas": {
            "color_fondo": COLOR_WARNING,
            "color_texto": COLOR_TEXT,
            "estilo_texto": ""
        }
    }
    
    @staticmethod
    def obtener_estilo_por_severidad(nivel: str) -> Dict[str, str]:
        """
        Devuelve los estilos correspondientes al nivel de severidad
        
        Args:
            nivel: str - Nivel de severidad ('bajo', 'medio', 'alto')
        
        Returns:
            Dict con los estilos correspondientes
        """
        niveles_validos = ["bajo", "medio", "alto"]
        if nivel not in niveles_validos:
            raise ValueError(f"Nivel de severidad debe ser uno de: {niveles_validos}")
        
        return {
            "bajo": {
                "color_fondo": Styles.COLOR_WARNING,
                "color_texto": Styles.COLOR_TEXT,
                "estilo_texto": ""
            },
            "medio": {
                "color_fondo": Styles.COLOR_SECONDARY,
                "color_texto": Styles.COLOR_TEXT,
                "estilo_texto": "bold"
            },
            "alto": {
                "color_fondo": Styles.COLOR_ERROR,
                "color_texto": Styles.COLOR_TEXT,
                "estilo_texto": "bold underline"
            }
        }.get(nivel)

    @staticmethod
    def obtener_estilo_patron(tipo_patron: str) -> Dict[str, str]:
        """
        Devuelve los estilos correspondientes al tipo de patrón detectado
        
        Args:
            tipo_patron: str - Tipo de patrón ('insulto', 'amenaza', etc.)
        
        Returns:
            Dict con los estilos correspondientes
        """
        return Styles.ESTILOS_PATRONES.get(tipo_patron.lower(), {
            "color_fondo": Styles.COLOR_WARNING,
            "color_texto": Styles.COLOR_TEXT,
            "estilo_texto": ""
        })

    @staticmethod
    def apply_styles():
        """Aplica estilos personalizados a los widgets ttk"""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Configuración general
        style.configure(".", font=Styles.FONT)
        
        # Estilo de botón principal
        style.configure(
            "Custom.TButton",
            font=Styles.FONT_BOLD,
            padding=(Styles.PADDING, Styles.PADDING_SMALL),
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_PRIMARY,
            bordercolor=Styles.COLOR_BORDER,
            relief="flat",
            focuscolor=Styles.COLOR_ACCENT_LIGHT,
            borderwidth=Styles.BORDER_WIDTH,
            anchor=Styles.ALIGNMENT_CENTER
        )
        
        # Añadir en styles.py o en apply_styles()
        style.configure(
            "Primary.TButton", 
            font=Styles.FONT_BOLD,
            padding=(Styles.PADDING, Styles.PADDING_SMALL),
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_PRIMARY,
            bordercolor=Styles.COLOR_BORDER,
            relief="flat", # Estilo plano
            cursor ="hand2",  # Cambia el cursor al pasar por encima
            focuscolor=Styles.COLOR_ACCENT_LIGHT,
            borderwidth=Styles.BORDER_WIDTH,
            anchor=Styles.ALIGNMENT_CENTER)
        
        

        style.configure("Primary.Large.TButton", 
                       foreground="white", 
                       background="#5921F3",  # Azul
                       font=('Helvetica', 12, 'bold'),
                       padding=10)
        
        style.configure("Accent.TButton", 
                       foreground="white", 
                       background="#000000",  # Azul
                       font=('Helvetica', 12, 'bold'),
                       padding=10)

        style.configure("Success.TButton", 
                       foreground="white", 
                       # Estilo de mouse hover
                       background="#064408",
                       focuscolor= Styles.COLOR_SUCCESS )  # Verde

        style.configure("Danger.TButton", 
                       foreground="white", 
                       background="#F44336",
                       focuscolor = Styles.COLOR_WARNING)  # Rojo
        
        # Primary Button (Azul)
        style.map("Primary.Large.TButton",
            background=[("active", "#6A32FF"), ("focus", "#7B44FF")],
            foreground=[("disabled", "#CCCCCC")]
        )

        # Accent Button (Negro)
        style.map("Accent.TButton",
            background=[("active", "#333333"), ("focus", "#555555")],
            foreground=[("disabled", "#AAAAAA")]
        )

        # Success Button (Verde)
        style.map("Success.TButton",
            background=[("active", "#1DDF34"), ("focus", Styles.COLOR_SUCCESS)],
            foreground=[("disabled", "#AAAAAA")]
        )

        # Danger Button (Rojo)
        style.map("Danger.TButton",
            background=[("active", "#FF1900"), ("focus", Styles.COLOR_WARNING)],
            foreground=[("disabled", "#DDDDDD")]
        )
        
        #Estilo para boton deshabilitado
        style.configure(
            "Custom.TButtonDisabled",
            font=Styles.FONT_BOLD,
            padding=(Styles.PADDING, Styles.PADDING_SMALL),
            foreground=Styles.COLOR_TEXT_LIGHT,
            background=Styles.COLOR_PRIMARY_DARK,
            bordercolor=Styles.COLOR_BORDER,
            relief="flat",
            focuscolor=Styles.COLOR_ACCENT_LIGHT,
            borderwidth=Styles.BORDER_WIDTH,
            anchor=Styles.ALIGNMENT_CENTER
        )

        # Estilo para boton importante
        style.configure(
            "Custom.TButtonImportant",
            font=Styles.FONT_BOLD,
            padding=(Styles.PADDING, Styles.PADDING_SMALL),
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_IMPORTANT,
            bordercolor=Styles.COLOR_BORDER,
            relief="flat",
            focuscolor=Styles.COLOR_ACCENT_LIGHT,
            borderwidth=Styles.BORDER_WIDTH,
            anchor=Styles.ALIGNMENT_CENTER
        )
        
        
        # Custom Tlabel mismo color que el fondo
        style.map(
            "Custom.TLabel",
            background=[
                ("active", Styles.COLOR_PRIMARY_DARK),
            ],
        )
        
        # style.map(
        #     "Custom.TLabelX",
        #     background=[
        #         ("active", Styles.COLOR_PRIMARY_DARK),
        #     ],
        # )
                
        style.configure(
            "Custom.TEntry",
            font=Styles.FONT,
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_PRIMARY_DARK,
            fieldbackground=Styles.COLOR_PRIMARY_DARK,
            insertbackground=Styles.COLOR_ACCENT,
            selectbackground=Styles.COLOR_ACCENT,
            selectforeground=Styles.COLOR_TEXT,
            relief="flat",
            bordercolor=Styles.COLOR_BORDER,
            padding=(Styles.PADDING_SMALL, Styles.PADDING)
        )
        
        style.configure(
            "Custom.TLabel",
            font=Styles.FONT,
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_PRIMARY
        )
        
        style.configure(
            "Custom.TLabelX",
            font=Styles.FONT,
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_BACKGROUND
            
        )
        
            
        
        style.map(
            "Custom.TbuttonDisabled",
            background=[
                ("active", Styles.COLOR_ACCENT),
                ("disabled", Styles.COLOR_TEXT_LIGHT)
            ],
            foreground=[
                ("active", Styles.COLOR_TEXT),
                ("disabled", Styles.COLOR_BACKGROUND)
            ],
            bordercolor=[
                ("active", Styles.COLOR_ACCENT_DARK),
                ("disabled", Styles.COLOR_BORDER)
            ]
        )

        style.map(
            "Custom.TButton",
            background=[
                ("pressed", Styles.COLOR_PRIMARY_DARK), 
                ("active", Styles.COLOR_ACCENT),
                ("disabled", Styles.COLOR_TEXT_LIGHT)
            ],
            foreground=[
                ("pressed", Styles.COLOR_TEXT), 
                ("active", Styles.COLOR_TEXT),
                ("disabled", Styles.COLOR_BACKGROUND)
            ],
            bordercolor=[
                ("pressed", Styles.COLOR_ACCENT_DARK),
                ("active", Styles.COLOR_ACCENT)
            ],
            lightcolor=[("pressed", Styles.COLOR_ACCENT_DARK)]
        )
        
        # Frame styles
        style.configure(
            "Custom.TFrame",
            background=Styles.COLOR_BACKGROUND,
            relief="flat",
            bordercolor=Styles.COLOR_BORDER
        )
        
        # Configuración para el área de texto (no ttk)
        style.configure(
            "Custom.TText",
            font=Styles.FONT,
            foreground=Styles.COLOR_TEXT,
            background=Styles.COLOR_PRIMARY_DARK,
            fieldbackground=Styles.COLOR_PRIMARY_DARK,
            insertbackground=Styles.COLOR_ACCENT,
            selectbackground=Styles.COLOR_ACCENT,
            selectforeground=Styles.COLOR_TEXT,
            relief="flat",
            wrap="word"
        )
        
        # Scrollbar styles
        style.configure(
            "Custom.Vertical.TScrollbar",
            background=Styles.COLOR_ACCENT_DARK,
            troughcolor=Styles.COLOR_BACKGROUND,
            bordercolor=Styles.COLOR_BORDER,
            arrowcolor=Styles.COLOR_ACCENT,
            gripcount=0
        )
        
        style.configure(
            "Custom.Horizontal.TScrollbar",
            background=Styles.COLOR_ACCENT_DARK,
            troughcolor=Styles.COLOR_BACKGROUND,
            bordercolor=Styles.COLOR_BORDER,
            arrowcolor=Styles.COLOR_ACCENT,
            gripcount=0
        )
        
        style.map(
            "Custom.Vertical.TScrollbar",
            background=[("active", Styles.COLOR_ACCENT)],
            arrowcolor=[("active", Styles.COLOR_TEXT)]
        )
        
        style.map(
            "Custom.Horizontal.TScrollbar",
            background=[("active", Styles.COLOR_ACCENT)],
            arrowcolor=[("active", Styles.COLOR_TEXT)]
        )

    @staticmethod
    def apply_window_style(root):
        """Aplica estilos a nivel de ventana"""
        root.configure(background=Styles.COLOR_BACKGROUND)
        
        try:
            root.iconbitmap(Styles.ICON_PATH)
        except Exception as e:
            print(f"Error setting window icon: {e}")
        
        # Configuraciones globales
        root.option_add("*Font", Styles.FONT)
        root.option_add("*Background", Styles.COLOR_BACKGROUND)
        root.option_add("*Foreground", Styles.COLOR_TEXT)
        root.option_add("*selectBackground", Styles.COLOR_ACCENT)
        root.option_add("*selectForeground", Styles.COLOR_TEXT)
        root.option_add("*insertBackground", Styles.COLOR_ACCENT)
        root.option_add("*highlightColor", Styles.COLOR_ACCENT)
        root.option_add("*highlightThickness", 1)
        root.option_add("*borderWidth", Styles.BORDER_WIDTH)
        
        # Configurar el cursor de entrada de texto
        root.option_add("*Text*insertWidth", 2)
        
        # Configurar el padding por defecto para los widgets
        root.option_add("*Padding", Styles.PADDING_SMALL)
        
    @staticmethod
    def show_msg(msg, title="Información", icon="info"):
        """Muestra un mensaje con estilo personalizado"""
        if icon == "info":
            messagebox.showinfo(title, msg)
        elif icon == "error":
            messagebox.showerror(title, msg)
        elif icon == "warning":
            messagebox.showwarning(title, msg)
            
    @staticmethod
    def show_confirm(msg, title="Confirmación"):
        """Muestra un diálogo de confirmación"""
        return messagebox.askyesno(title, msg)
        
    @staticmethod
    def create_tooltip(widget, text):
        """Crea un tooltip para un widget"""
        return ToolTip(widget, text)

styles = Styles()