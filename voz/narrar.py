"""Voz oficial de los canales (voz G rápida). Uso:
   python narrar.py "texto a narrar" salida.wav
Requisitos: pip install qwen-tts  (acceso a huggingface.co y *.hf.co)
"""
import sys, torch, soundfile as sf, os
from qwen_tts import Qwen3TTSModel
AQUI=os.path.dirname(os.path.abspath(__file__))
REF=os.path.join(AQUI,"voz_oficial_referencia.wav")
REF_TXT="El ferrocarril recorría la sierra muy despacio. Ramón, el revisor, corrió hasta el tercer vagón: ¡la rueda estaba rota!"
dev="cuda" if torch.cuda.is_available() else "cpu"
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map=dev, dtype=torch.bfloat16)
prompt=m.create_voice_clone_prompt(ref_audio=REF, ref_text=REF_TXT)
w,sr=m.generate_voice_clone(text=sys.argv[1], language="Spanish", voice_clone_prompt=prompt)
sf.write(sys.argv[2], w[0], sr)
