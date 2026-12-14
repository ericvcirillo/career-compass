"""Gera as faixas MP3 de um audiobook de estudo a partir dos roteiros em texto.

Uso:
    python gerar_audio.py <pasta-audio> [--album "Nome"] [--so 02 05]

<pasta-audio>/roteiro/NN-slug.txt  ->  <pasta-audio>/NN - Titulo.mp3

Formato do roteiro:
    Primeira linha "# Titulo da faixa" (vira o nome do arquivo; não é lida).
    Parágrafos separados por linha em branco.
    Parágrafo que começa com "EN:" sai na voz em inglês.

Precisa de: pip install edge-tts, e ffmpeg no PATH.
"""
import argparse, asyncio, os, re, subprocess, sys, tempfile, unicodedata

try:
    import edge_tts
except ImportError:
    sys.exit("Falta o edge-tts. Instale com: pip install edge-tts (e o ffmpeg: winget install ffmpeg)")

PT = ("pt-BR-ThalitaMultilingualNeural", "+0%")
EN = ("en-US-AndrewMultilingualNeural", "-5%")
PARALELO = 4


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


async def falar(texto, voz, caminho):
    for tentativa in range(5):
        try:
            await edge_tts.Communicate(texto, voz[0], rate=voz[1]).save(caminho)
            if os.path.getsize(caminho) > 1000:
                return
        except Exception as e:
            print(f"  nova tentativa {tentativa + 1}: {e}")
        await asyncio.sleep(3)
    raise RuntimeError("falhou: " + texto[:60])


async def faixa(pasta, nome, album, total, tmp, sem):
    async with sem:
        num = nome[:2]
        bruto = open(os.path.join(pasta, "roteiro", nome), encoding="utf-8").read().strip()
        linhas = bruto.splitlines()
        titulo = linhas[0].lstrip("# ").strip() if linhas and linhas[0].startswith("#") else nome[3:-4].replace("-", " ")
        corpo = "\n".join(linhas[1:]) if linhas and linhas[0].startswith("#") else bruto
        paragrafos = [p.strip() for p in re.split(r"\n\s*\n", corpo) if p.strip()]
        partes = []
        for i, p in enumerate(paragrafos):
            ingles = p.startswith("EN:")
            saida = os.path.join(tmp, f"{num}-{i:03d}.mp3")
            await falar(p[3:].strip() if ingles else p, EN if ingles else PT, saida)
            partes.append(saida)
        silencio = os.path.join(tmp, "silencio.mp3")
        if not os.path.exists(silencio):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                            "-t", "0.8", "-b:a", "48k", silencio], check=True)
        lista = os.path.join(tmp, f"{num}.txt")
        with open(lista, "w", encoding="utf-8") as f:
            for j, p in enumerate(partes):
                if j:
                    f.write(f"file '{silencio}'\n")
                f.write(f"file '{p}'\n")
        arquivo = os.path.join(pasta, f"{num} - {sem_acento(titulo)}.mp3")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                        "-ac", "1", "-ar", "24000", "-b:a", "64k",
                        "-metadata", f"title={num} {titulo}", "-metadata", f"album={album}",
                        "-metadata", "artist=Estudo", "-metadata", f"track={int(num)}/{total}", arquivo], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arquivo],
                                   capture_output=True, text=True).stdout or 0)
        print(f"{int(dur // 60)}:{int(dur % 60):02d}  {arquivo}", flush=True)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta")
    ap.add_argument("--album", default="Estudo para entrevista")
    ap.add_argument("--so", nargs="*", help="números das faixas a (re)gerar, ex.: 02 05")
    a = ap.parse_args()
    nomes = sorted(f for f in os.listdir(os.path.join(a.pasta, "roteiro")) if re.match(r"\d\d-.*\.txt$", f))
    total = len(nomes)
    if a.so:
        nomes = [n for n in nomes if n[:2] in a.so]
    tmp = tempfile.mkdtemp(prefix="audiobook-")
    sem = asyncio.Semaphore(PARALELO)
    await asyncio.gather(*(faixa(a.pasta, n, a.album, total, tmp, sem) for n in nomes))


asyncio.run(main())
