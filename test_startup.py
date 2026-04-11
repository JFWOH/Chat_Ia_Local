import time
import sys
import os

# Adiciona o diretório atual ao path
sys.path.append(os.getcwd())

print("Iniciando teste de startup...")
start_time = time.time()

try:
    print("Importando módulos principais...")
    from backend.semantic_cache import SemanticCache
    from backend.ollama_client import OllamaClient
    
    print(f"Imports concluídos em {time.time() - start_time:.4f}s")
    
    print("Inicializando SemanticCache (deve ser rápido devido ao lazy loading)...")
    cache_start = time.time()
    cache = SemanticCache()
    print(f"SemanticCache inicializado em {time.time() - cache_start:.4f}s")
    
    print("Verificando se o modelo NÃO foi carregado ainda...")
    if cache._model is None:
        print("SUCESSO: Modelo não carregado inicialmente.")
    else:
        print("FALHA: Modelo carregado prematuramente.")
        
    print("Inicializando OllamaClient...")
    client_start = time.time()
    client = OllamaClient()
    print(f"OllamaClient inicializado em {time.time() - client_start:.4f}s")
    
    print("Teste de Lazy Loading: Chamando get_embedding pela primeira vez...")
    first_call_start = time.time()
    # Isso deve demorar um pouco pois vai carregar o modelo
    cache.get_embedding("Teste de carregamento")
    print(f"Primeira chamada (carregamento) levou {time.time() - first_call_start:.4f}s")
    
    if cache._model is not None:
        print("SUCESSO: Modelo carregado após primeira chamada.")
    else:
        print("FALHA: Modelo não carregado após chamada.")

    print(f"Tempo total de execução: {time.time() - start_time:.4f}s")
    
except Exception as e:
    print(f"ERRO FATAL: {e}")
    import traceback
    traceback.print_exc()
