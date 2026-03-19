import numpy as np
from utils.logger import setup_logger


class VoiceHandler:
    def __init__(self):
        self.logger = setup_logger()
        self.model = None
        self.processor = None
        # Whisper é carregado apenas na primeira chamada a transcribe()
        self._loaded = False

    def _load_whisper(self):
        """Carrega o modelo Whisper sob demanda (lazy-load)."""
        if self._loaded:
            return
        try:
            import torch
            from transformers import WhisperProcessor, WhisperForConditionalGeneration

            self.processor = WhisperProcessor.from_pretrained("openai/whisper-tiny")
            self.model = WhisperForConditionalGeneration.from_pretrained("openai/whisper-tiny")

            if torch.cuda.is_available():
                self.model = self.model.to("cuda")
                self.logger.info("Whisper model loaded on GPU")
            else:
                self.logger.info("Whisper model loaded on CPU")

            self._loaded = True
        except Exception as e:
            self.logger.error(f"Error loading Whisper model: {str(e)}")
            self.model = None
            self.processor = None

    def transcribe(self, audio_data: np.ndarray) -> str:
        """Transcribe audio data to text"""
        self._load_whisper()

        if self.model is None or self.processor is None:
            self.logger.error("Whisper model not initialized")
            return ""

        try:
            import torch

            audio_data = audio_data.astype(np.float32)
            if len(audio_data.shape) > 1:
                audio_data = audio_data.mean(axis=1)

            # Normalização segura — evita divisão por zero em silêncio
            max_val = np.max(np.abs(audio_data))
            if max_val > 0:
                audio_data = audio_data / max_val

            input_features = self.processor(
                audio_data,
                sampling_rate=16000,
                return_tensors="pt"
            ).input_features

            if torch.cuda.is_available():
                input_features = input_features.to("cuda")

            predicted_ids = self.model.generate(input_features)
            transcription = self.processor.batch_decode(
                predicted_ids,
                skip_special_tokens=True
            )[0]

            return transcription.strip()

        except Exception as e:
            self.logger.error(f"Error in transcription: {str(e)}")
            return ""
