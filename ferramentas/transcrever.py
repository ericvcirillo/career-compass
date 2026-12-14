"""Transcreve a gravação de uma entrevista (ou de um treino) no próprio computador.

Nada é enviado para a internet: o modelo de transcrição roda aqui (na primeira vez
ele é baixado, algumas centenas de MB). Serve para áudio ou vídeo (mp3, m4a, wav,
mp4, mkv, webm).

Uso:
    python ferramentas/transcrever.py <arquivo>                 # português
    python ferramentas/transcrever.py <arquivo> --idioma en     # conversa em inglês
    python ferramentas/transcrever.py <arquivo> --idioma auto   # detecta o idioma
    python ferramentas/transcrever.py <arquivo> --modelo medium # mais preciso e mais lento

Saída: <arquivo>.txt ao lado do original, um trecho por linha com o tempo [mm:ss].

Precisa de: pip install faster-whisper
"""
import argparse
import sys
import time
from pathlib import Path

try:
    from faster_whisper import WhisperModel
except ImportError:
    sys.exit("Falta o faster-whisper. Instale com: pip install faster-whisper")


def ler_audio(caminho):
    """Decodifica para 16 kHz mono. Faz o trabalho aqui porque a versão 19 do pacote
    av quebrou a leitura interna do faster-whisper."""
    import av
    import numpy as np
    partes = []
    with av.open(str(caminho)) as arquivo:
        reamostrar = av.AudioResampler(format="s16", layout="mono", rate=16000)
        for quadro in arquivo.decode(audio=0):
            for q in reamostrar.resample(quadro):
                partes.append(q.to_ndarray().reshape(-1))
        for q in reamostrar.resample(None):
            partes.append(q.to_ndarray().reshape(-1))
    if not partes:
        sys.exit(f"Nenhum áudio encontrado em {caminho}")
    return np.concatenate(partes).astype(np.float32) / 32768.0


def tempo(segundos):
    m, s = divmod(int(segundos), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("--idioma", default="pt", help="pt, en, es... ou auto")
    ap.add_argument("--modelo", default="small", help="tiny, base, small (padrão), medium, large-v3")
    a = ap.parse_args()

    origem = Path(a.arquivo)
    if not origem.exists():
        sys.exit(f"Arquivo não encontrado: {origem}")
    destino = origem.with_name(origem.name + ".txt")

    print(f"Carregando o modelo '{a.modelo}' (na primeira vez ele é baixado)...", flush=True)
    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    inicio = time.time()
    trechos, info = modelo.transcribe(ler_audio(origem), language=None if a.idioma == "auto" else a.idioma,
                                      vad_filter=True, beam_size=5)
    print(f"Idioma: {info.language}. Duração: {tempo(info.duration)}. Transcrevendo...", flush=True)

    linhas = []
    for t in trechos:
        linhas.append(f"[{tempo(t.start)}] {t.text.strip()}")
        if len(linhas) % 50 == 0:
            print(f"  {tempo(t.end)} de {tempo(info.duration)}", flush=True)
    cabecalho = (f"Transcrição automática de {origem.name} ({tempo(info.duration)}, idioma {info.language}).\n"
                 "Pode ter erros em nomes, siglas e números: confira com o áudio antes de citar.\n\n")
    destino.write_text(cabecalho + "\n".join(linhas) + "\n", encoding="utf-8")
    print(f"Pronto em {tempo(time.time() - inicio)}: {destino}")


if __name__ == "__main__":
    main()
