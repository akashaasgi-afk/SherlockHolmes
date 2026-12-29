"""Gaia's ears: a model trained on the ratings of human listeners scores each WAV file from 1 to 10.
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu ; pip install audiobox_aesthetics soundfile
python3 tools/ears/hear.py a.wav b.wav
CE enjoyment, CU usefulness, PC complexity, PQ production quality. Model: facebook/audiobox-aesthetics, CC-BY 4.0.
It is a guide, not a judge: a person's ears decide."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, soundfile as sf, torch
from audiobox_aesthetics.infer import initialize_predictor
p = initialize_predictor()
for f in sys.argv[1:]:
    n = sf.info(f).duration; o = []
    for a in np.linspace(3, max(3, n - 22), 3):
        x, r = sf.read(f, start=int(a * 44100), stop=int((a + 18) * 44100), dtype="float32")
        o.append(p.forward([{"path": torch.from_numpy(x.T.copy()), "sample_rate": r}])[0])
    print(f, {k: round(float(np.mean([q[k] for q in o])), 2) for k in o[0]}, flush=True)
