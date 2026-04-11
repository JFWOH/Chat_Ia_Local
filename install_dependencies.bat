@echo off
echo Limpando dependencias conflitantes...
pip uninstall torch torchaudio torchvision -y
pip uninstall sentence-transformers transformers huggingface-hub -y
pip uninstall numpy -y

echo Instalando dependencias corretas...
pip install torch==2.2.0+cu118 torchaudio==2.2.0+cu118 --index-url https://download.pytorch.org/whl/cu118

pip install -r requirements.txt

echo Verificando instalacao...
python -c "import torch; print(f'PyTorch version: {torch.__version__}')"
python -c "import torchaudio; print(f'TorchAudio version: {torchaudio.__version__}')"
python -c "import sentence_transformers; print('Sentence Transformers OK')"
python -c "import transformers; print('Transformers OK')"

echo Instalacao concluida!
pause
