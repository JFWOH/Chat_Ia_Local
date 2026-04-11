#!/usr/bin/env python3
"""
Teste Simples da Interface de Chat
"""

import customtkinter as ctk
import threading
import time

class TestChatWindow:
    def __init__(self):
        self.setup_window()
        
    def setup_window(self):
        """Configurar janela de teste"""
        self.window = ctk.CTk()
        self.window.title("🧪 Teste da Interface de Chat")
        self.window.geometry("800x600")
        self.window.configure(fg_color="#1a202c")
        
        # Container principal
        main_frame = ctk.CTkFrame(
            self.window,
            fg_color="#2d3748",
            corner_radius=12
        )
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title = ctk.CTkLabel(
            main_frame,
            text="🧪 Teste da Interface de Chat",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#f7fafc"
        )
        title.pack(pady=(20, 30))
        
        # Chat display
        self.chat_display = ctk.CTkTextbox(
            main_frame,
            font=ctk.CTkFont(family="Segoe UI", size=11),
            fg_color="#1a202c",
            text_color="#f7fafc",
            height=300
        )
        self.chat_display.pack(fill="x", padx=20, pady=(0, 20))
        
        # Input frame
        input_frame = ctk.CTkFrame(
            main_frame,
            fg_color="#4a5568",
            corner_radius=8
        )
        input_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        # Message input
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
        
        # Bind Enter key
        self.message_input.bind("<Return>", self.on_return_press)
        self.message_input.bind("<Shift-Return>", self.on_shift_return_press)
        
        # Send button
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
        self.send_button.pack(side="right", padx=(0, 15), pady=15)
        
        # Status label
        self.status_label = ctk.CTkLabel(
            main_frame,
            text="✅ Interface carregada - Teste o Enter e o botão Enviar",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#68d391"
        )
        self.status_label.pack(pady=10)
        
        # Add welcome message
        self.add_welcome_message()
        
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
            self.message_input.configure(text_color="#a0aec0")
    
    def send_message(self, event=None):
        """Send message to chat"""
        message = self.message_input.get("0.0", "end-1c").strip()
        if not message or message == "Digite sua mensagem aqui...":
            return
            
        # Clear input field
        self.message_input.delete("0.0", "end")
        
        # Add user message
        self.add_message("👤 Você", message)
        
        # Simulate AI response
        self.status_label.configure(text="🤖 Gerando resposta...")
        threading.Thread(target=self.simulate_response, args=(message,), daemon=True).start()
        
    def simulate_response(self, user_message):
        """Simulate AI response"""
        time.sleep(1)  # Simulate processing time
        
        # Simple response logic
        if "olá" in user_message.lower() or "oi" in user_message.lower():
            response = "Olá! Como posso ajudá-lo hoje?"
        elif "ajuda" in user_message.lower():
            response = "Estou aqui para ajudar! Você pode me fazer perguntas sobre qualquer assunto."
        elif "teste" in user_message.lower():
            response = "✅ Teste funcionando perfeitamente! A interface está respondendo corretamente."
        else:
            response = f"Recebi sua mensagem: '{user_message}'. Esta é uma resposta de teste da interface."
        
        # Add response to chat
        self.add_message("🤖 Assistente", response)
        self.status_label.configure(text="✅ Resposta enviada com sucesso!")
        
    def add_message(self, sender, message):
        """Add message to chat display"""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M")
        
        # Add message with timestamp
        self.chat_display.insert("end", f"\n[{timestamp}] {sender}:\n{message}\n")
        self.chat_display.see("end")
        
    def add_welcome_message(self):
        """Add welcome message"""
        welcome = """
╔══════════════════════════════════════════════════════════════╗
║                    Teste da Interface de Chat                ║
║                                                              ║
║  🧪 Como testar:                                             ║
║     • Digite uma mensagem e pressione Enter                 ║
║     • Ou clique no botão "Enviar"                           ║
║     • Use Shift+Enter para nova linha                       ║
║     • Teste palavras como "olá", "ajuda", "teste"           ║
║                                                              ║
║  🎯 Status: Interface carregada e pronta para teste!        ║
╚══════════════════════════════════════════════════════════════╝
"""
        self.chat_display.insert("end", welcome)
        
    def run(self):
        """Executar teste"""
        self.window.mainloop()

if __name__ == "__main__":
    print("🧪 Iniciando teste da interface...")
    test = TestChatWindow()
    test.run()
