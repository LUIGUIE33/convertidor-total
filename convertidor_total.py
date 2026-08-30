import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import subprocess
import threading
from PIL import Image
import shutil
from pathlib import Path

class ConvertidorMultipropósito:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Convertidor Total - Audio/Video/Imágenes")
        self.ventana.geometry("1000x700")
        self.ventana.resizable(False, False)
        
        # Color scheme
        self.bg_principal = "#1a1a2e"
        self.bg_secundario = "#16213e"
        self.bg_terciario = "#0f3460"
        self.color_acento = "#e94560"
        self.color_exito = "#00d4ff"
        self.color_advertencia = "#ffa500"
        self.texto_principal = "#ffffff"
        self.texto_secundario = "#b0b0b0"
        
        self.ventana.configure(bg=self.bg_principal)
        
        # Variables
        self.archivo_seleccionado = tk.StringVar(value="Sin archivo seleccionado")
        self.formato_destino = tk.StringVar(value="mp3")
        self.calidad = tk.StringVar(value="192")
        self.carpeta_origen = tk.StringVar(value="")
        self.progreso_actual = tk.DoubleVar(value=0)
        self.estado_texto = tk.StringVar(value="Listo")
        
        self._crear_interfaz()
    
    def _crear_interfaz(self):
        # ========== ENCABEZADO ==========
        frame_header = tk.Frame(self.ventana, bg=self.color_acento, height=70)
        frame_header.pack(fill="x", padx=0, pady=0)
        frame_header.pack_propagate(False)
        
        titulo = tk.Label(
            frame_header,
            text="⚡ CONVERTIDOR TOTAL",
            font=("Arial", 22, "bold"),
            bg=self.color_acento,
            fg=self.texto_principal
        )
        titulo.pack(pady=10)
        
        subtitulo = tk.Label(
            frame_header,
            text="Audio • Video • Imágenes",
            font=("Arial", 10),
            bg=self.color_acento,
            fg="#ffcccc"
        )
        subtitulo.pack()
        
        # ========== NOTEBOOK (PESTAÑAS) ==========
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Estilo de las pestañas
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background=self.bg_principal)
        style.configure('TNotebook.Tab', font=("Arial", 10, "bold"))
        
        # ========== TAB 1: AUDIO/VIDEO ==========
        self.tab_av = tk.Frame(self.notebook, bg=self.bg_principal)
        self.notebook.add(self.tab_av, text="📹 Audio/Video")
        self._crear_tab_audio_video()
        
        # ========== TAB 2: CONVERTIR IMÁGENES ==========
        self.tab_img = tk.Frame(self.notebook, bg=self.bg_principal)
        self.notebook.add(self.tab_img, text="🖼️  Imágenes")
        self._crear_tab_imagenes()
        
        # ========== TAB 3: COMPRIMIR IMÁGENES ==========
        self.tab_compress = tk.Frame(self.notebook, bg=self.bg_principal)
        self.notebook.add(self.tab_compress, text="📦 Comprimir")
        self._crear_tab_comprimir()
        
        # ========== BARRA DE ESTADO (ABAJO) ==========
        frame_status = tk.Frame(self.ventana, bg=self.bg_secundario, height=60)
        frame_status.pack(fill="x", padx=0, pady=0)
        frame_status.pack_propagate(False)
        
        label_estado = tk.Label(
            frame_status,
            textvariable=self.estado_texto,
            font=("Arial", 10),
            bg=self.bg_secundario,
            fg=self.color_exito
        )
        label_estado.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.barra_progreso = ttk.Progressbar(
            frame_status,
            variable=self.progreso_actual,
            maximum=100,
            length=400,
            mode='determinate'
        )
        self.barra_progreso.pack(anchor="w", padx=15, pady=(0, 10), fill="x", expand=True)
    
    def _crear_seccion(self, parent, titulo, padx=20, pady=15):
        """Crea un divisor de sección"""
        frame = tk.Frame(parent, bg=parent.cget("bg"))
        frame.pack(pady=(pady if pady else 0, 10), fill="x", padx=padx)
        
        label = tk.Label(
            frame,
            text=titulo,
            font=("Arial", 11, "bold"),
            bg=parent.cget("bg"),
            fg=self.color_exito
        )
        label.pack(anchor="w")
        
        linea = tk.Frame(frame, bg=self.color_acento, height=2)
        linea.pack(fill="x", pady=(3, 0))
    
    # ========== TAB 1: AUDIO/VIDEO ==========
    def _crear_tab_audio_video(self):
        self._crear_seccion(self.tab_av, "📹 CONVERTIDOR AUDIO/VIDEO")
        
        # Marco principal
        frame_main = tk.Frame(self.tab_av, bg=self.bg_principal)
        frame_main.pack(fill="both", expand=True, padx=20, pady=10)
        
        # --- Seleccionar archivo ---
        frame_archivo = tk.Frame(frame_main, bg=self.bg_principal)
        frame_archivo.pack(fill="x", pady=10)
        
        btn_archivo = tk.Button(
            frame_archivo,
            text="📂 Seleccionar archivo",
            command=self._seleccionar_archivo_av,
            bg=self.color_exito,
            fg=self.bg_principal,
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            cursor="hand2",
            relief="flat"
        )
        btn_archivo.pack(side="left", padx=5)
        
        label_archivo = tk.Label(
            frame_archivo,
            textvariable=self.archivo_seleccionado,
            font=("Arial", 9),
            bg=self.bg_principal,
            fg=self.texto_secundario
        )
        label_archivo.pack(side="left", padx=10, fill="x", expand=True)
        
        # --- Formatos disponibles ---
        frame_formatos = tk.Frame(frame_main, bg=self.bg_principal)
        frame_formatos.pack(fill="x", pady=20)
        
        label_formatos = tk.Label(
            frame_formatos,
            text="🎵 Formato de salida:",
            font=("Arial", 10, "bold"),
            bg=self.bg_principal,
            fg=self.texto_principal
        )
        label_formatos.pack(anchor="w", pady=(0, 10))
        
        formatos = [
            ("MP3 (Audio comprimido)", "mp3"),
            ("WAV (Audio sin compresión)", "wav"),
            ("AAC (Audio alta calidad)", "aac"),
            ("FLAC (Audio sin pérdida)", "flac"),
            ("M4A (iTunes)", "m4a"),
            ("OGG (Audio libre)", "ogg"),
            ("AVI (Video)", "avi"),
            ("MOV (Video QuickTime)", "mov"),
            ("WMV (Video Windows)", "wmv"),
        ]
        
        frame_radios = tk.Frame(frame_main, bg=self.bg_principal)
        frame_radios.pack(fill="x", pady=10)
        
        for i, (texto, valor) in enumerate(formatos):
            if i % 3 == 0:
                fila = tk.Frame(frame_main, bg=self.bg_principal)
                fila.pack(fill="x", pady=5)
            
            rb = tk.Radiobutton(
                fila,
                text=texto,
                variable=self.formato_destino,
                value=valor,
                font=("Arial", 9),
                bg=self.bg_principal,
                fg=self.texto_principal,
                selectcolor=self.bg_secundario,
                activebackground=self.bg_principal,
                activeforeground=self.color_exito,
                cursor="hand2"
            )
            rb.pack(side="left", padx=20)
        
        # --- Calidad ---
        frame_calidad = tk.Frame(frame_main, bg=self.bg_principal)
        frame_calidad.pack(fill="x", pady=20)
        
        label_calidad = tk.Label(
            frame_calidad,
            text="⚙️  Bitrate (calidad):",
            font=("Arial", 10, "bold"),
            bg=self.bg_principal,
            fg=self.texto_principal
        )
        label_calidad.pack(anchor="w", pady=(0, 10))
        
        bitrates = ["128 (Básica)", "192 (Buena)", "256 (Muy buena)", "320 (Máxima)"]
        valores_br = ["128", "192", "256", "320"]
        
        for texto, valor in zip(bitrates, valores_br):
            rb = tk.Radiobutton(
                frame_calidad,
                text=texto,
                variable=self.calidad,
                value=valor,
                font=("Arial", 9),
                bg=self.bg_principal,
                fg=self.texto_principal,
                selectcolor=self.bg_secundario,
                activebackground=self.bg_principal,
                activeforeground=self.color_exito,
                cursor="hand2"
            )
            rb.pack(anchor="w", pady=3)
        
        # Botón convertir
        btn_convertir = tk.Button(
            frame_main,
            text="🚀 CONVERTIR AHORA",
            command=self._convertir_av,
            bg=self.color_acento,
            fg=self.texto_principal,
            font=("Arial", 12, "bold"),
            padx=30,
            pady=12,
            cursor="hand2",
            relief="flat"
        )
        btn_convertir.pack(pady=20)
    
    # ========== TAB 2: CONVERTIR IMÁGENES ==========
    def _crear_tab_imagenes(self):
        self._crear_seccion(self.tab_img, "🖼️  CONVERTIDOR DE IMÁGENES")
        
        frame_main = tk.Frame(self.tab_img, bg=self.bg_principal)
        frame_main.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Carpeta de origen
        frame_carpeta = tk.Frame(frame_main, bg=self.bg_principal)
        frame_carpeta.pack(fill="x", pady=10)
        
        btn_carpeta = tk.Button(
            frame_carpeta,
            text="📁 Seleccionar carpeta",
            command=self._seleccionar_carpeta,
            bg=self.color_exito,
            fg=self.bg_principal,
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            cursor="hand2",
            relief="flat"
        )
        btn_carpeta.pack(side="left", padx=5)
        
        self.label_carpeta_img = tk.Label(
            frame_carpeta,
            text="Sin carpeta",
            font=("Arial", 9),
            bg=self.bg_principal,
            fg=self.texto_secundario
        )
        self.label_carpeta_img.pack(side="left", padx=10, fill="x", expand=True)
        
        # Formato destino
        frame_fmt = tk.Frame(frame_main, bg=self.bg_principal)
        frame_fmt.pack(fill="x", pady=20)
        
        label_fmt = tk.Label(
            frame_fmt,
            text="🎨 Convertir a formato:",
            font=("Arial", 10, "bold"),
            bg=self.bg_principal,
            fg=self.texto_principal
        )
        label_fmt.pack(anchor="w", pady=(0, 10))
        
        self.var_fmt_img = tk.StringVar(value="jpg")
        
        formatos_img = [
            ("JPG (Comprimido, pequeño)", "jpg"),
            ("PNG (Sin compresión, calidad)", "png"),
            ("WEBP (Moderno, optimizado)", "webp"),
            ("BMP (Sin compresión)", "bmp"),
        ]
        
        for texto, valor in formatos_img:
            rb = tk.Radiobutton(
                frame_main,
                text=texto,
                variable=self.var_fmt_img,
                value=valor,
                font=("Arial", 9),
                bg=self.bg_principal,
                fg=self.texto_principal,
                selectcolor=self.bg_secundario,
                activebackground=self.bg_principal,
                activeforeground=self.color_exito,
                cursor="hand2"
            )
            rb.pack(anchor="w", pady=5)
        
        # Botón convertir
        btn_conv_img = tk.Button(
            frame_main,
            text="🚀 CONVERTIR IMÁGENES",
            command=self._convertir_imagenes,
            bg=self.color_acento,
            fg=self.texto_principal,
            font=("Arial", 12, "bold"),
            padx=30,
            pady=12,
            cursor="hand2",
            relief="flat"
        )
        btn_conv_img.pack(pady=20)
    
    # ========== TAB 3: COMPRIMIR IMÁGENES ==========
    def _crear_tab_comprimir(self):
        self._crear_seccion(self.tab_compress, "📦 COMPRESOR DE IMÁGENES")
        
        frame_main = tk.Frame(self.tab_compress, bg=self.bg_principal)
        frame_main.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Carpeta origen
        frame_carpeta = tk.Frame(frame_main, bg=self.bg_principal)
        frame_carpeta.pack(fill="x", pady=10)
        
        btn_carpeta = tk.Button(
            frame_carpeta,
            text="📁 Seleccionar carpeta",
            command=self._seleccionar_carpeta_compress,
            bg=self.color_exito,
            fg=self.bg_principal,
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            cursor="hand2",
            relief="flat"
        )
        btn_carpeta.pack(side="left", padx=5)
        
        self.label_carpeta_compress = tk.Label(
            frame_carpeta,
            text="Sin carpeta",
            font=("Arial", 9),
            bg=self.bg_principal,
            fg=self.texto_secundario
        )
        self.label_carpeta_compress.pack(side="left", padx=10, fill="x", expand=True)
        
        # Calidad
        frame_calidad = tk.Frame(frame_main, bg=self.bg_principal)
        frame_calidad.pack(fill="x", pady=20)
        
        label_calidad = tk.Label(
            frame_calidad,
            text="⚙️  Nivel de compresión:",
            font=("Arial", 10, "bold"),
            bg=self.bg_principal,
            fg=self.texto_principal
        )
        label_calidad.pack(anchor="w", pady=(0, 10))
        
        self.var_calidad_compress = tk.StringVar(value="80")
        
        calidades = [
            ("Máxima compresión (50%) - Calidad baja", "50"),
            ("Alta compresión (65%) - Calidad media", "65"),
            ("Media compresión (80%) - Buena calidad", "80"),
            ("Baja compresión (90%) - Máxima calidad", "90"),
        ]
        
        for texto, valor in calidades:
            rb = tk.Radiobutton(
                frame_main,
                text=texto,
                variable=self.var_calidad_compress,
                value=valor,
                font=("Arial", 9),
                bg=self.bg_principal,
                fg=self.texto_principal,
                selectcolor=self.bg_secundario,
                activebackground=self.bg_principal,
                activeforeground=self.color_exito,
                cursor="hand2"
            )
            rb.pack(anchor="w", pady=5)
        
        # Info
        info_frame = tk.Frame(frame_main, bg=self.bg_secundario, relief="flat", bd=1)
        info_frame.pack(fill="x", pady=20, padx=10)
        
        info_text = tk.Label(
            info_frame,
            text="💡 Las imágenes comprimidas se guardarán en una carpeta 'comprimidas_optimizadas'",
            font=("Arial", 9),
            bg=self.bg_secundario,
            fg=self.color_advertencia,
            wraplength=500,
            justify="left",
            padx=10,
            pady=10
        )
        info_text.pack(anchor="w")
        
        # Botón comprimir
        btn_compress = tk.Button(
            frame_main,
            text="🚀 COMPRIMIR IMÁGENES",
            command=self._comprimir_imagenes,
            bg=self.color_acento,
            fg=self.texto_principal,
            font=("Arial", 12, "bold"),
            padx=30,
            pady=12,
            cursor="hand2",
            relief="flat"
        )
        btn_compress.pack(pady=20)
    
    # ========== FUNCIONES ==========
    
    def _seleccionar_archivo_av(self):
        archivo = filedialog.askopenfilename(
            title="Selecciona un archivo",
            filetypes=[
                ("Videos", "*.mp4 *.avi *.mkv *.mov *.flv *.wmv"),
                ("Audios", "*.mp3 *.wav *.aac *.flac *.m4a *.ogg"),
                ("Todos", "*.*")
            ]
        )
        if archivo:
            self.archivo_seleccionado.set(os.path.basename(archivo))
            self.archivo_av_ruta = archivo
    
    def _seleccionar_carpeta(self):
        carpeta = filedialog.askdirectory(title="Selecciona carpeta con imágenes")
        if carpeta:
            self.carpeta_origen.set(carpeta)
            self.label_carpeta_img.config(text=carpeta)
    
    def _seleccionar_carpeta_compress(self):
        carpeta = filedialog.askdirectory(title="Selecciona carpeta con imágenes")
        if carpeta:
            self.carpeta_compress = carpeta
            self.label_carpeta_compress.config(text=carpeta)
    
    def _convertir_av(self):
        if not hasattr(self, 'archivo_av_ruta'):
            messagebox.showwarning("Advertencia", "Selecciona un archivo primero")
            return
        
        self.estado_texto.set("Verificando FFmpeg...")
        self.ventana.update()
        
        # Verificar FFmpeg
        try:
            subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "FFmpeg no está instalado.\n\n"
                "Instálalo con:\n"
                "pip install ffmpeg-python\n\n"
                "O descarga desde: https://ffmpeg.org/download.html"
            )
            self.estado_texto.set("Error: FFmpeg no encontrado")
            return
        
        # Procesar en thread
        thread = threading.Thread(target=self._convertir_av_thread)
        thread.start()
    
    def _convertir_av_thread(self):
        try:
            archivo_entrada = self.archivo_av_ruta
            carpeta_salida = os.path.dirname(archivo_entrada)
            nombre_base = os.path.splitext(os.path.basename(archivo_entrada))[0]
            formato = self.formato_destino.get()
            bitrate = self.calidad.get()
            
            archivo_salida = os.path.join(carpeta_salida, f"{nombre_base}_convertido.{formato}")
            
            self.estado_texto.set(f"Convirtiendo a {formato}...")
            self.progreso_actual.set(50)
            self.ventana.update()
            
            # Comando FFmpeg
            cmd = [
                "ffmpeg",
                "-i", archivo_entrada,
                "-b:a", f"{bitrate}k",
                "-y",
                archivo_salida
            ]
            
            subprocess.run(cmd, capture_output=True, check=True)
            
            self.progreso_actual.set(100)
            self.estado_texto.set("✅ ¡Conversión completada!")
            
            messagebox.showinfo(
                "Éxito",
                f"Archivo convertido:\n\n{archivo_salida}\n\nTamaño: {self._obtener_tamaño(archivo_salida)}"
            )
            
            self.progreso_actual.set(0)
            self.estado_texto.set("Listo")
            self.archivo_seleccionado.set("Sin archivo")
            
        except Exception as e:
            self.estado_texto.set("❌ Error en conversión")
            messagebox.showerror("Error", f"Ocurrió un error:\n{str(e)}")
            self.progreso_actual.set(0)
    
    def _convertir_imagenes(self):
        carpeta = self.carpeta_origen.get()
        
        if not carpeta:
            messagebox.showwarning("Advertencia", "Selecciona una carpeta")
            return
        
        thread = threading.Thread(target=self._convertir_imagenes_thread)
        thread.start()
    
    def _convertir_imagenes_thread(self):
        try:
            carpeta = self.carpeta_origen.get()
            formato = self.var_fmt_img.get()
            
            archivos = [f for f in os.listdir(carpeta) 
                       if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'))]
            
            if not archivos:
                messagebox.showinfo("Info", "No hay imágenes en la carpeta")
                return
            
            convertidas = 0
            total = len(archivos)
            
            for idx, archivo in enumerate(archivos):
                self.estado_texto.set(f"Convirtiendo {idx+1}/{total}...")
                self.progreso_actual.set((idx+1) / total * 100)
                self.ventana.update()
                
                ruta_entrada = os.path.join(carpeta, archivo)
                nombre_base = os.path.splitext(archivo)[0]
                ruta_salida = os.path.join(carpeta, f"{nombre_base}_convertida.{formato}")
                
                img = Image.open(ruta_entrada)
                if img.mode == 'RGBA' and formato == 'jpg':
                    fondo = Image.new('RGB', img.size, (255, 255, 255))
                    fondo.paste(img, mask=img.split()[3])
                    img = fondo
                
                img.save(ruta_salida, quality=95)
                convertidas += 1
            
            self.estado_texto.set("✅ ¡Conversión completada!")
            messagebox.showinfo(
                "Éxito",
                f"Se convirtieron {convertidas} imágenes a .{formato}"
            )
            
            self.progreso_actual.set(0)
            self.estado_texto.set("Listo")
            
        except Exception as e:
            self.estado_texto.set("❌ Error")
            messagebox.showerror("Error", str(e))
            self.progreso_actual.set(0)
    
    def _comprimir_imagenes(self):
        if not hasattr(self, 'carpeta_compress'):
            messagebox.showwarning("Advertencia", "Selecciona una carpeta")
            return
        
        thread = threading.Thread(target=self._comprimir_imagenes_thread)
        thread.start()
    
    def _comprimir_imagenes_thread(self):
        try:
            carpeta = self.carpeta_compress
            calidad = int(self.var_calidad_compress.get())
            
            archivos = [f for f in os.listdir(carpeta) 
                       if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'))]
            
            if not archivos:
                messagebox.showinfo("Info", "No hay imágenes en la carpeta")
                return
            
            carpeta_salida = os.path.join(carpeta, "comprimidas_optimizadas")
            os.makedirs(carpeta_salida, exist_ok=True)
            
            comprimidas = 0
            tamaño_original = 0
            tamaño_comprimido = 0
            
            for idx, archivo in enumerate(archivos):
                self.estado_texto.set(f"Comprimiendo {idx+1}/{len(archivos)}...")
                self.progreso_actual.set((idx+1) / len(archivos) * 100)
                self.ventana.update()
                
                ruta_entrada = os.path.join(carpeta, archivo)
                ruta_salida = os.path.join(carpeta_salida, archivo)
                
                tamaño_original += os.path.getsize(ruta_entrada)
                
                img = Image.open(ruta_entrada)
                img.save(ruta_salida, quality=calidad, optimize=True)
                
                tamaño_comprimido += os.path.getsize(ruta_salida)
                comprimidas += 1
            
            reduccion = ((tamaño_original - tamaño_comprimido) / tamaño_original * 100) if tamaño_original > 0 else 0
            
            self.estado_texto.set("✅ ¡Compresión completada!")
            messagebox.showinfo(
                "Éxito",
                f"✅ {comprimidas} imágenes comprimidas\n\n"
                f"📁 Carpeta: comprimidas_optimizadas\n\n"
                f"Reducción: {reduccion:.1f}%\n"
                f"Original: {self._obtener_tamaño_total(tamaño_original)}\n"
                f"Comprimido: {self._obtener_tamaño_total(tamaño_comprimido)}"
            )
            
            self.progreso_actual.set(0)
            self.estado_texto.set("Listo")
            
        except Exception as e:
            self.estado_texto.set("❌ Error")
            messagebox.showerror("Error", str(e))
            self.progreso_actual.set(0)
    
    def _obtener_tamaño(self, ruta):
        try:
            size = os.path.getsize(ruta)
            if size < 1024:
                return f"{size} B"
            elif size < 1024*1024:
                return f"{size/1024:.2f} KB"
            else:
                return f"{size/(1024*1024):.2f} MB"
        except:
            return "?"
    
    def _obtener_tamaño_total(self, bytes):
        if bytes < 1024:
            return f"{bytes} B"
        elif bytes < 1024*1024:
            return f"{bytes/1024:.2f} KB"
        else:
            return f"{bytes/(1024*1024):.2f} MB"

if __name__ == "__main__":
    ventana = tk.Tk()
    app = ConvertidorMultipropósito(ventana)
    ventana.mainloop()
