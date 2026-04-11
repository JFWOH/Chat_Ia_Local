import customtkinter as ctk
from typing import Optional, Callable
import threading
import traceback
import markdown
from tkinter import scrolledtext, font
import sounddevice as sd
import soundfile as sf
import numpy as np
from datetime import datetime
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from tkinter import filedialog, messagebox
from .styles import COLORS, FONTS, SPACING, BORDER_RADIUS, BUTTON_STYLES, FRAME_STYLES, INPUT_STYLES, MESSAGE_STYLES, ICONS, WELCOME_MESSAGE, apply_button_style, apply_frame_style, apply_input_style

print("Iniciando ChatApplication")

class ModernChatDisplay(scrolledtext.ScrolledText):
    """Custom chat display with modern styling"""
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.setup_styling()
        
    def setup_styling(self):
        """Apply modern styling to the chat display"""
        # Configure tags for different message types
        self.tag_configure("user_message", **MESSAGE_STYLES["user"])
        self.tag_configure("assistant_message", **MESSAGE_STYLES["assistant"])
        self.tag_configure("system_message", **MESSAGE_STYLES["system"])
        
        self.tag_configure("timestamp", 
                          foreground=COLORS["text_timestamp"],
                          font=FONTS["caption"])
        
        self.tag_configure("sender", 
                          foreground=COLORS["primary"],
                          font=FONTS["body_bold"])
        
        self.tag_configure("code_block", 
                          background=COLORS["code_bg"],
                          foreground=COLORS["code_text"],
                          font=FONTS["code"],
                          lmargin1=30, lmargin2=30,
                          rmargin=30,
                          spacing1=5, spacing3=5)
        
        self.tag_configure("highlight", 
                          background=COLORS["highlight"],
                          foreground=COLORS["text_primary"])

class ChatWindow:
    def __init__(self, master: ctk.CTk, app):
        self.master = master
        self.app = app
        self.is_recording = False
        self.audio_data = []
        self.last_assistant_index = None
        self.stream = None

        self.setup_ui()
        
    def setup_ui(self):
        """Initialize modern UI components"""
        # Configure main window styling
        self.master.configure(fg_color=COLORS["bg_dark"])
        
        # Main container with modern styling
        self.main_frame = ctk.CTkFrame(
            self.master,
            **FRAME_STYLES["main"]
        )
        self.main_frame.pack(fill="both", expand=True, padx=SPACING["md"], pady=SPACING["md"])
        
        # Header section
        self.setup_header()
        
        # Chat display with modern styling
        self.setup_chat_display()
        
        # Control panel
        self.setup_control_panel()
        
        # Input section
        self.setup_input_section()
        
    def setup_header(self):
        """Setup modern header section"""
        header_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent",
            height=60
        )
        header_frame.pack(fill="x", padx=20, pady=(20, 10))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text="🤖 Local AI Chat",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#f7fafc"
        )
        title_label.pack(side="left", padx=(0, 20))
        
        # Status indicator
        self.status_label = ctk.CTkLabel(
            header_frame,
            text="● Online",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#68d391"
        )
        self.status_label.pack(side="right", padx=(0, 10))
        
    def setup_chat_display(self):
        """Setup modern chat display"""
        # Chat container
        chat_container = ctk.CTkFrame(
            self.main_frame,
            fg_color="#1a202c",
            corner_radius=8
        )
        chat_container.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # Chat display with custom styling
        self.chat_display = ModernChatDisplay(
            chat_container,
            wrap="word",
            font=("Segoe UI", 11),
            bg="#1a202c",
            fg="#f7fafc",
            insertbackground="#f7fafc",
            selectbackground="#4a5568",
            relief="flat",
            borderwidth=0,
            padx=15,
            pady=15
        )
        self.chat_display.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Add welcome message then lock to read-only
        self.add_welcome_message()
        self.chat_display.configure(state="disabled")

    def setup_control_panel(self):
        """Setup modern control panel"""
        control_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#4a5568",
            corner_radius=8,
            height=80
        )
        control_frame.pack(fill="x", padx=20, pady=(0, 15))
        control_frame.pack_propagate(False)
        
        # Model selection
        model_container = ctk.CTkFrame(control_frame, fg_color="transparent")
        model_container.pack(side="left", fill="y", padx=15, pady=10)
        
        model_label = ctk.CTkLabel(
            model_container,
            text="Model:",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#e2e8f0"
        )
        model_label.pack(anchor="w")
        
        self.model_menu = ctk.CTkOptionMenu(
            model_container,
            values=self.app.get_available_models(),
            command=self.change_model,
            fg_color="#2d3748",
            button_color="#1a202c",
            button_hover_color="#4a5568",
            text_color="#f7fafc",
            font=ctk.CTkFont(family="Segoe UI", size=11)
        )
        self.model_menu.pack(anchor="w", pady=(5, 0))
        self.model_menu.set(self.app.config.get_model())
        
        # Temperature control
        temp_container = ctk.CTkFrame(control_frame, fg_color="transparent")
        temp_container.pack(side="left", fill="y", padx=30, pady=10)
        
        temp_label = ctk.CTkLabel(
            temp_container,
            text="Temperature:",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#e2e8f0"
        )
        temp_label.pack(anchor="w")
        
        temp_slider_frame = ctk.CTkFrame(temp_container, fg_color="transparent")
        temp_slider_frame.pack(fill="x", pady=(5, 0))
        
        self.temp_slider = ctk.CTkSlider(
            temp_slider_frame,
            from_=0.1,
            to=1.0,
            number_of_steps=9,
            command=self.update_temperature,
            fg_color="#2d3748",
            progress_color="#4299e1",
            button_color="#1a202c",
            button_hover_color="#4a5568",
            width=150
        )
        self.temp_slider.pack(side="left", padx=(0, 10))
        self.temp_slider.set(0.7)
        
        self.temp_value = ctk.CTkLabel(
            temp_slider_frame,
            text="0.7",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color="#f7fafc",
            width=30
        )
        self.temp_value.pack(side="left")
        
        # Action buttons
        button_container = ctk.CTkFrame(control_frame, fg_color="transparent")
        button_container.pack(side="right", fill="y", padx=15, pady=10)
        
        self.pdf_button = ctk.CTkButton(
            button_container,
            text="📄 Exportar Todas",
            command=self.export_chat_to_pdf,
            fg_color="#4299e1",
            hover_color="#3182ce",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            height=32,
            corner_radius=6
        )
        self.pdf_button.pack(pady=(0, 5))
        
        self.clear_button = ctk.CTkButton(
            button_container,
            text="🗑️ Clear Chat",
            command=self.clear_chat,
            fg_color="#e53e3e",
            hover_color="#c53030",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            height=32,
            corner_radius=6
        )
        self.clear_button.pack()
        
    def setup_input_section(self):
        """Setup modern input section"""
        input_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#4a5568",
            corner_radius=8
        )
        input_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        # Message input with modern styling - using Textbox for better control
        self.message_input = ctk.CTkTextbox(
            input_frame,
            font=ctk.CTkFont(family="Segoe UI", size=12),
            fg_color="#2d3748",
            border_color="#1a202c",
            text_color="#f7fafc",
            height=40,
            corner_radius=6
        )
        
        # Add placeholder text
        self.message_input.insert("0.0", "Digite sua mensagem aqui...")
        self.message_input.bind("<FocusIn>", self.on_focus_in)
        self.message_input.bind("<FocusOut>", self.on_focus_out)
        self.message_input.pack(side="left", fill="x", expand=True, padx=15, pady=15)
        
        # Bind Enter key to send message (without Shift for new line)
        self.message_input.bind("<Return>", self.on_return_press)
        self.message_input.bind("<Shift-Return>", self.on_shift_return_press)
        
        # Voice recording button
        self.voice_button = ctk.CTkButton(
            input_frame,
            text="🎤",
            width=50,
            height=40,
            command=self.toggle_recording,
            fg_color="#38a169",
            hover_color="#2f855a",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=16),
            corner_radius=6
        )
        self.voice_button.pack(side="right", padx=(0, 10), pady=15)
        
        # Send button - more prominent
        self.send_button = ctk.CTkButton(
            input_frame,
            text="Enviar",
            width=80,
            height=40,
            command=self.send_message,
            fg_color="#4299e1",
            hover_color="#3182ce",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            corner_radius=6
        )
        self.send_button.pack(side="right", padx=(0, 10), pady=15)

        # Garante foco no campo de entrada ao iniciar
        self.message_input.focus_set()

    def add_welcome_message(self):
        """Add a professional welcome message"""
        self.chat_display.insert("end", WELCOME_MESSAGE)
        self.chat_display.tag_add("system_message", "1.0", "end")
        self.chat_display.see("end")
        
    def update_temperature(self, value):
        """Update temperature value display and model setting"""
        temp = float(value)
        self.temp_value.configure(text=f"{temp:.1f}")
        self.app.ollama_client.set_temperature(temp)
        self.app.config.set_temperature(temp)
        
    def change_model(self, model_name):
        """Change the current model"""
        self.app.change_model(model_name)
        self.add_message("System", f"{ICONS['system']} Model changed to: {model_name}")
        
    def on_return_press(self, event):
        """Handle Return key press - send message"""
        self.send_message()
        return "break"  # Prevent default behavior
    
    def on_shift_return_press(self, event):
        """Handle Shift+Return - new line"""
        # Allow default behavior for new line
        return None
    
    def on_focus_in(self, event):
        """Handle focus in - clear placeholder if needed"""
        current_text = self.message_input.get("0.0", "end-1c").strip()
        if current_text == "Digite sua mensagem aqui...":
            self.message_input.delete("0.0", "end")
            self.message_input.configure(text_color="#f7fafc")
    
    def on_focus_out(self, event):
        """Handle focus out - add placeholder if empty"""
        current_text = self.message_input.get("0.0", "end-1c").strip()
        if not current_text:
            self.message_input.insert("0.0", "Digite sua mensagem aqui...")
            self.message_input.configure(text_color="gray")

    def send_message(self, event=None):
        """Send message to chat"""
        message = self.message_input.get("0.0", "end-1c").strip()
        if not message or message == "Digite sua mensagem aqui...":
            return
        self.message_input.delete("0.0", "end")
        self.add_message("You", message)
        self.app.save_message("user", message)
        threading.Thread(target=self._generate_thread, args=(message,), daemon=True).start()

    def _generate_thread(self, message: str):
        """
        Geração síncrona em thread de background — sem asyncio, sem event loop.
        Usa requests.post com stream=True via OllamaClient.generate().
        """
        try:
            if not self.app.rate_limiter.check():
                self._schedule_ui(lambda: self.add_message("System", "⚠️ Rate limit excedido. Aguarde."))
                return

            cached = self.app.semantic_cache.get(message)
            if cached:
                self._schedule_ui(lambda: self.add_message("Assistant", cached))
                return

            prompt_embedding = self.app.semantic_cache.get_embedding(message)
            full_response = ""
            first_chunk = True

            for chunk in self.app.ollama_client.generate(message):
                full_response += chunk
                if first_chunk:
                    self._schedule_ui(lambda: self.add_message("Assistant", ""))
                    first_chunk = False
                snapshot = full_response
                self._schedule_ui(lambda s=snapshot: self.update_response(s))
            if full_response and not full_response.startswith("⚠️"):
                self.app.semantic_cache.add(message, full_response, embedding=prompt_embedding)
                self.app.save_message("assistant", full_response)

        except Exception as e:
            tb = traceback.format_exc()
            print(f"\n{'='*60}\nDEBUG _generate_thread ERROR:\n{tb}\n{'='*60}\n")
            self._schedule_ui(lambda: self.add_message("System", f"⚠️ Erro: {e}"))

    def generate_response(self, message: str):
        """Entry point chamado externamente pelo app."""
        threading.Thread(target=self._generate_thread, args=(message,), daemon=True).start()

    def _schedule_ui(self, fn):
        """Schedule a callable to run safely on the main Tkinter thread"""
        self.master.after(0, fn)

    def add_message(self, sender: str, message: str):
        """Add a message to the chat display with proper styling"""
        timestamp = datetime.now().strftime("%H:%M")
        tag_map = {
            "You": "user_message",
            "Assistant": "assistant_message",
            "System": "system_message",
        }
        msg_tag = tag_map.get(sender, "system_message")

        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"\n[{timestamp}] {sender}:\n", "timestamp")
        msg_start = self.chat_display.index("end")
        self.chat_display.insert("end", f"{message}\n", msg_tag)
        self.chat_display.see("end")
        self.chat_display.configure(state="disabled")

        if sender == "Assistant":
            self.last_assistant_index = msg_start

    def update_response(self, message: str):
        """Update the in-progress streaming assistant response"""
        if self.last_assistant_index:
            self.chat_display.configure(state="normal")
            self.chat_display.delete(self.last_assistant_index, "end-1c")
            self.chat_display.insert(self.last_assistant_index, f"{message}\n", "assistant_message")
            self.chat_display.see("end")
            self.chat_display.configure(state="disabled")

    def toggle_recording(self):
        """Toggle voice recording on/off"""
        if not self.is_recording:
            self.start_recording()
        else:
            self.stop_recording()

    def start_recording(self):
        """Start capturing audio from microphone"""
        self.is_recording = True
        self.audio_data = []
        self.voice_button.configure(text="⏹", fg_color="#e53e3e", hover_color="#c53030")

        def callback(indata, frames, time, status):
            self.audio_data.extend(indata.copy())

        self.stream = sd.InputStream(callback=callback)
        self.stream.start()

    def stop_recording(self):
        """Stop recording, transcribe audio and populate input field"""
        self.is_recording = False
        self.voice_button.configure(text="🎤", fg_color="#38a169", hover_color="#2f855a")

        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None

        if self.audio_data:
            audio_array = np.array(self.audio_data)
            text = self.app.voice_handler.transcribe(audio_array)
            if text:
                self.message_input.delete("0.0", "end")
                self.message_input.insert("0.0", text)
                self.message_input.configure(text_color="#f7fafc")
                self.send_message()

    def export_chat_to_pdf(self):
        """Export assistant responses to PDF"""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Salvar Respostas do Chat como PDF"
        )
        if not file_path:
            return

        try:
            # Get ranges for all assistant messages
            ranges = self.chat_display.tag_ranges("assistant_message")
            
            if not ranges:
                messagebox.showwarning("Aviso", "Nenhuma resposta do assistente encontrada.")
                return
            
            assistant_responses = []
            # Iterate through ranges in pairs (start, end)
            for i in range(0, len(ranges), 2):
                start = ranges[i]
                end = ranges[i+1]
                response = self.chat_display.get(start, end).strip()
                if response:
                    assistant_responses.append(response)
            
            if not assistant_responses:
                messagebox.showwarning("Aviso", "Nenhuma resposta válida encontrada.")
                return
                
            self._save_to_pdf(file_path, assistant_responses, "Respostas do Chat")
            
            messagebox.showinfo("Sucesso", f"Respostas salvas em:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar PDF: {e}")

    def _save_to_pdf(self, file_path, responses, title):
        """Helper to save content to PDF"""
        c = canvas.Canvas(file_path, pagesize=letter)
        width, height = letter
        
        # Title
        c.setFont("Helvetica-Bold", 16)
        c.drawString(40, height - 40, f"{title} - Local AI")
        
        # Content
        c.setFont("Helvetica", 11)
        margin = 40
        y = height - 80
        line_height = 14
        
        for response in responses:
            if response.strip():
                # Add response header if multiple responses
                if len(responses) > 1:
                    c.setFont("Helvetica-Bold", 12)
                    c.drawString(margin, y, "🤖 Resposta do Assistente:")
                    y -= line_height
                
                # Add response content
                c.setFont("Helvetica", 11)
                words = response.split()
                line = ""
                
                for word in words:
                    test_line = line + " " + word if line else word
                    if c.stringWidth(test_line, "Helvetica", 11) < width - 2 * margin:
                        line = test_line
                    else:
                        if line:
                            c.drawString(margin, y, line)
                            y -= line_height
                            if y < margin + 40:
                                c.showPage()
                                y = height - 40
                        line = word
                
                if line:
                    c.drawString(margin, y, line)
                    y -= line_height * 2
                
                if y < margin + 40:
                    c.showPage()
                    y = height - 40
        
        c.save()
    
    def clear_chat(self):
        """Clear the chat display and start a new conversation session."""
        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")
        self.last_assistant_index = None
        self.add_welcome_message()
        # Nova sessão no backend
        self.app.new_conversation()

    def update_model_dropdown(self, models: list):
        """Atualiza o dropdown com os modelos instalados no Ollama."""
        if models:
            self.model_menu.configure(values=models)
            current = self.app.config.get_model()
            if current in models:
                self.model_menu.set(current)
            else:
                self.model_menu.set(models[0])