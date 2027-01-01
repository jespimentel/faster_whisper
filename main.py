import os
import traceback
from datetime import datetime
from pathlib import Path
from faster_whisper import WhisperModel

os.environ["HF_HUB_OFFLINE"] = "1"

BASE_DIR = Path(__file__).resolve().parent
PASTA_TRABALHO = Path(r"C:\Users\pimentel\Desktop\meus_scripts")
MIDIAS_DIR = PASTA_TRABALHO / "entrada"
TRANSCRICOES_DIR = PASTA_TRABALHO / "saida"
MODEL_PATH = BASE_DIR / "models" / "medium"
LOG_ERROS = TRANSCRICOES_DIR / "erros.log"

EXTENSOES_AUDIO = {
    ".aac", ".aiff", ".amr", ".ape", ".asf", ".flac", ".m4a", ".m4b", ".mp2", ".mp3",
    ".mpc", ".oga", ".ogg", ".opus", ".ra", ".wav", ".wave", ".wma", ".wv",
    ".avi", ".m4v", ".mkv", ".mov", ".mp4", ".mpeg", ".mpg", ".ts", ".vob", ".webm", ".wmv",
}

MIDIAS_DIR.mkdir(parents=True, exist_ok=True)
TRANSCRICOES_DIR.mkdir(parents=True, exist_ok=True)

arquivos_midia = sorted(
    p for p in MIDIAS_DIR.iterdir()
    if p.is_file() and p.suffix.lower() in EXTENSOES_AUDIO
)

if not arquivos_midia:
    print(f"Nenhum arquivo de audio encontrado em: {MIDIAS_DIR}")
    raise SystemExit(0)

model = WhisperModel(str(MODEL_PATH), device="cpu", compute_type="int8", local_files_only=True)

ok = 0
pulados = 0
falhas = 0

for idx, path_midia in enumerate(arquivos_midia, start=1):
    saida_md = TRANSCRICOES_DIR / f"{path_midia.stem}.md"
    print(f"\n[{idx}/{len(arquivos_midia)}] {path_midia.name}")

    if saida_md.exists():
        print(f"Pulando (ja existe): {saida_md}")
        pulados += 1
        continue

    try:
        segments, info = model.transcribe(str(path_midia), beam_size=5)

        with open(saida_md, "w", encoding="utf-8") as f:
            f.write(f"# Transcricao: {path_midia.name}\n\n")
            f.write(f"Idioma: {info.language} ({info.language_probability:.2%})\n\n")
            f.flush()

            for segment in segments:
                linha = f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text.strip()}\n"
                print(linha, end="")
                f.write(linha)
                f.flush()

        print(f"Salvo em: {saida_md}")
        ok += 1
    except Exception as exc:
        falhas += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Falha ao transcrever {path_midia.name}: {exc}")

        with open(LOG_ERROS, "a", encoding="utf-8") as log_f:
            log_f.write(f"[{timestamp}] {path_midia.name} -> {exc}\n")
            log_f.write(traceback.format_exc() + "\n")

print(f"\nResumo: {ok} transcritos | {pulados} pulados | {falhas} falhas")