#!/usr/bin/env python3
"""
Demonstração das Melhorias da Interface Local AI Chat
"""

import customtkinter as ctk
from tkinter import messagebox
import threading
import time

class FeatureDemo:
    def __init__(self):
        self.setup_demo_window()
        
    def setup_demo_window(self):
        """Configurar janela de demonstração"""
        self.demo_window = ctk.CTk()
        self.demo_window.title("🎨 Demonstração - Interface Moderna")
        self.demo_window.geometry("800x600")
        self.demo_window.configure(fg_color="#1a202c")
        
        # Container principal
        main_frame = ctk.CTkFrame(
            self.demo_window,
            fg_color="#2d3748",
            corner_radius=12
        )
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title = ctk.CTkLabel(
            main_frame,
            text="🚀 Melhorias da Interface",
            font=ctk.CTkFont(family="Segoe UI", size=28, weight="bold"),
            text_color="#f7fafc"
        )
        title.pack(pady=(30, 20))
        
        # Lista de melhorias
        self.create_feature_list(main_frame)
        
        # Botões de demonstração
        self.create_demo_buttons(main_frame)
        
    def create_feature_list(self, parent):
        """Criar lista de melhorias implementadas"""
        features_frame = ctk.CTkFrame(
            parent,
            fg_color="#4a5568",
            corner_radius=8
        )
        features_frame.pack(fill="x", padx=30, pady=20)
        
        features = [
            "🎨 Design moderno e profissional",
            "🎯 Paleta de cores consistente",
            "📝 Tipografia elegante (Segoe UI)",
            "📱 Layout responsivo e intuitivo",
            "🎪 Elementos visuais aprimorados",
            "🎛️ Controles organizados",
            "🤖 Seleção dinâmica de modelos",
            "🌡️ Controle de temperatura visual",
            "🎤 Interface de voz integrada",
            "📄 Exportação PDF elegante",
            "🗑️ Botão de limpar chat",
            "💬 Mensagem de boas-vindas informativa",
            "⚡ Sistema de cache semântico",
            "📊 Indicador de status online"
        ]
        
        for i, feature in enumerate(features):
            feature_label = ctk.CTkLabel(
                features_frame,
                text=feature,
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color="#e2e8f0"
            )
            feature_label.pack(anchor="w", padx=20, pady=5)
            
    def create_demo_buttons(self, parent):
        """Criar botões de demonstração"""
        buttons_frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        buttons_frame.pack(fill="x", padx=30, pady=20)
        
        # Botão de cores
        colors_btn = ctk.CTkButton(
            buttons_frame,
            text="🎨 Ver Paleta de Cores",
            command=self.show_color_palette,
            fg_color="#4299e1",
            hover_color="#3182ce",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            height=35,
            corner_radius=6
        )
        colors_btn.pack(pady=5)
        
        # Botão de tipografia
        typography_btn = ctk.CTkButton(
            buttons_frame,
            text="📝 Ver Tipografia",
            command=self.show_typography,
            fg_color="#68d391",
            hover_color="#48bb78",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            height=35,
            corner_radius=6
        )
        typography_btn.pack(pady=5)
        
        # Botão de componentes
        components_btn = ctk.CTkButton(
            buttons_frame,
            text="🎛️ Ver Componentes",
            command=self.show_components,
            fg_color="#ed8936",
            hover_color="#dd6b20",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            height=35,
            corner_radius=6
        )
        components_btn.pack(pady=5)
        
        # Botão de iniciar aplicação
        start_btn = ctk.CTkButton(
            buttons_frame,
            text="🚀 Iniciar Aplicação",
            command=self.start_application,
            fg_color="#e53e3e",
            hover_color="#c53030",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            height=45,
            corner_radius=8
        )
        start_btn.pack(pady=20)
        
    def show_color_palette(self):
        """Mostrar paleta de cores"""
        color_window = ctk.CTkToplevel(self.demo_window)
        color_window.title("🎨 Paleta de Cores")
        color_window.geometry("400x500")
        color_window.configure(fg_color="#1a202c")
        
        colors = {
            "Primária": "#4299e1",
            "Sucesso": "#68d391", 
            "Erro": "#e53e3e",
            "Aviso": "#ed8936",
            "Fundo Escuro": "#1a202c",
            "Fundo Médio": "#2d3748",
            "Texto Primário": "#f7fafc",
            "Texto Secundário": "#e2e8f0"
        }
        
        for name, color in colors.items():
            color_frame = ctk.CTkFrame(color_window, fg_color="transparent")
            color_frame.pack(fill="x", padx=20, pady=5)
            
            color_box = ctk.CTkFrame(
                color_frame,
                fg_color=color,
                width=50,
                height=30
            )
            color_box.pack(side="left", padx=(0, 10))
            
            color_label = ctk.CTkLabel(
                color_frame,
                text=f"{name}: {color}",
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color="#f7fafc"
            )
            color_label.pack(side="left")
            
    def show_typography(self):
        """Mostrar tipografia"""
        typo_window = ctk.CTkToplevel(self.demo_window)
        typo_window.title("📝 Tipografia")
        typo_window.geometry("500x400")
        typo_window.configure(fg_color="#1a202c")
        
        typography_samples = [
            ("Título", "Segoe UI", 24, "bold"),
            ("Subtítulo", "Segoe UI", 16, "bold"),
            ("Corpo", "Segoe UI", 11, "normal"),
            ("Corpo Bold", "Segoe UI", 11, "bold"),
            ("Código", "Consolas", 10, "normal"),
            ("Legenda", "Segoe UI", 9, "normal")
        ]
        
        for name, family, size, weight in typography_samples:
            sample_frame = ctk.CTkFrame(typo_window, fg_color="transparent")
            sample_frame.pack(fill="x", padx=20, pady=10)
            
            sample_label = ctk.CTkLabel(
                sample_frame,
                text=f"{name}: The quick brown fox jumps over the lazy dog",
                font=ctk.CTkFont(family=family, size=size, weight=weight),
                text_color="#f7fafc"
            )
            sample_label.pack(anchor="w")
            
    def show_components(self):
        """Mostrar componentes da interface"""
        comp_window = ctk.CTkToplevel(self.demo_window)
        comp_window.title("🎛️ Componentes")
        comp_window.geometry("600x500")
        comp_window.configure(fg_color="#1a202c")
        
        # Container principal
        main_comp = ctk.CTkFrame(
            comp_window,
            fg_color="#2d3748",
            corner_radius=12
        )
        main_comp.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_comp,
            text="Componentes da Interface",
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color="#f7fafc"
        ).pack(pady=20)
        
        # Seletor de modelo
        model_frame = ctk.CTkFrame(main_comp, fg_color="#4a5568", corner_radius=8)
        model_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(
            model_frame,
            text="Model:",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#e2e8f0"
        ).pack(anchor="w", padx=15, pady=5)
        
        model_menu = ctk.CTkOptionMenu(
            model_frame,
            values=["phi3-mini:latest", "phi3:latest", "deepseek-coder:6.7b", "qwen2.5:latest"],
            fg_color="#2d3748",
            button_color="#1a202c",
            text_color="#f7fafc"
        )
        model_menu.pack(anchor="w", padx=15, pady=(0, 10))
        
        # Slider de temperatura
        temp_frame = ctk.CTkFrame(main_comp, fg_color="#4a5568", corner_radius=8)
        temp_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(
            temp_frame,
            text="Temperature:",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#e2e8f0"
        ).pack(anchor="w", padx=15, pady=5)
        
        temp_slider = ctk.CTkSlider(
            temp_frame,
            from_=0.1,
            to=1.0,
            fg_color="#2d3748",
            progress_color="#4299e1",
            button_color="#1a202c"
        )
        temp_slider.pack(fill="x", padx=15, pady=(0, 10))
        
        # Botões
        buttons_frame = ctk.CTkFrame(main_comp, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkButton(
            buttons_frame,
            text="📄 Export PDF",
            fg_color="#4299e1",
            hover_color="#3182ce",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            height=32,
            corner_radius=6
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            buttons_frame,
            text="🗑️ Clear Chat",
            fg_color="#e53e3e",
            hover_color="#c53030",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            height=32,
            corner_radius=6
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            buttons_frame,
            text="🎤",
            width=50,
            height=32,
            fg_color="#38a169",
            hover_color="#2f855a",
            text_color="#ffffff",
            font=ctk.CTkFont(family="Segoe UI", size=16),
            corner_radius=6
        ).pack(side="right", padx=5)
        
    def start_application(self):
        """Iniciar a aplicação principal"""
        try:
            import subprocess
            subprocess.Popen(["python", "app.py"])
            messagebox.showinfo("Sucesso", "Aplicação iniciada com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao iniciar aplicação: {e}")
            
    def run(self):
        """Executar demonstração"""
        self.demo_window.mainloop()

if __name__ == "__main__":
    demo = FeatureDemo()
    demo.run()
