import sys
import os
import inspect

# Add current directory to path
sys.path.append(os.getcwd())

print("Iniciando verificação de integridade da GUI...")

try:
    print("Tentando importar ChatWindow...")
    from gui.chat_window import ChatWindow
    print("✅ ChatWindow importado com sucesso.")
    
    print("\nVerificando métodos essenciais:")
    required_methods = [
        'add_message', 
        'update_response', 
        'generate_response', 
        'send_message',
        'export_current_response',
        'add_export_button_after_response'
    ]
    
    missing = []
    for method in required_methods:
        if hasattr(ChatWindow, method):
            print(f"✅ Método '{method}' encontrado.")
        else:
            print(f"❌ ERRO: Método '{method}' NÃO encontrado.")
            missing.append(method)
            
    if missing:
        print(f"\n❌ A classe ChatWindow está incompleta. Métodos faltando: {missing}")
        print("\nMétodos disponíveis na classe:")
        print([m for m in dir(ChatWindow) if not m.startswith('__')])
    else:
        print("\n✅ A classe ChatWindow parece íntegra e possui todos os métodos esperados.")
        
except ImportError as e:
    print(f"❌ Erro de importação: {e}")
except Exception as e:
    print(f"❌ Erro inesperado: {e}")
    import traceback
    traceback.print_exc()
