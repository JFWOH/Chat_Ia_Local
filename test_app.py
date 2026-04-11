#!/usr/bin/env python3
"""
Teste Rápido da Aplicação Principal
"""

import sys
import traceback

def test_app_import():
    """Testa se a aplicação pode ser importada sem erros"""
    try:
        print("🧪 Testando importação da aplicação...")
        
        # Testa importação dos módulos principais
        import customtkinter as ctk
        print("✅ CustomTkinter importado com sucesso")
        
        from gui.chat_window import ChatWindow
        print("✅ ChatWindow importado com sucesso")
        
        from gui.styles import COLORS, FONTS, SPACING, BORDER_RADIUS, BUTTON_STYLES, FRAME_STYLES, INPUT_STYLES, MESSAGE_STYLES, ICONS, WELCOME_MESSAGE
        print("✅ Styles importados com sucesso")
        
        from utils.config import Config
        print("✅ Config importado com sucesso")
        
        from backend.ollama_client import OllamaClient
        print("✅ OllamaClient importado com sucesso")
        
        print("\n🎉 Todos os módulos importados com sucesso!")
        return True
        
    except Exception as e:
        print(f"❌ Erro na importação: {e}")
        print("\n📋 Traceback completo:")
        traceback.print_exc()
        return False

def test_chat_window_creation():
    """Testa se a ChatWindow pode ser criada sem erros"""
    try:
        print("\n🧪 Testando criação da ChatWindow...")
        
        import customtkinter as ctk
        from gui.chat_window import ChatWindow
        
        # Cria uma janela temporária
        root = ctk.CTk()
        root.withdraw()  # Esconde a janela
        
        # Cria um mock da aplicação
        class MockApp:
            def __init__(self):
                self.config = type('Config', (), {
                    'get_model': lambda self: 'phi3-mini:latest',
                    'get_theme': lambda self: 'dark',
                    'get_performance_mode': lambda self: 'performance'
                })()
                
            def get_available_models(self):
                return ["phi3-mini:latest", "phi3:latest"]
                
            def change_model(self, model):
                pass
                
            @property
            def ollama_client(self):
                return type('OllamaClient', (), {
                    'set_temperature': lambda self, x: None,
                    'generate': lambda self, x: []
                })()
                
            @property
            def voice_handler(self):
                return type('VoiceHandler', (), {
                    'transcribe': lambda self, x: "test"
                })()
        
        # Cria a ChatWindow
        app = MockApp()
        chat_window = ChatWindow(root, app)
        
        print("✅ ChatWindow criada com sucesso!")
        
        # Limpa
        root.destroy()
        return True
        
    except Exception as e:
        print(f"❌ Erro na criação da ChatWindow: {e}")
        print("\n📋 Traceback completo:")
        traceback.print_exc()
        return False

def main():
    """Executa todos os testes"""
    print("🚀 Iniciando testes da aplicação principal...\n")
    
    # Teste 1: Importação
    if not test_app_import():
        print("\n❌ Teste de importação falhou!")
        return False
    
    # Teste 2: Criação da ChatWindow
    if not test_chat_window_creation():
        print("\n❌ Teste de criação da ChatWindow falhou!")
        return False
    
    print("\n🎉 Todos os testes passaram com sucesso!")
    print("✅ A aplicação está pronta para uso!")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
