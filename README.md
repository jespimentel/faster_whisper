# Transcrição de áudio offline em lote com `faster-whisper` (`medium`, `cpu`, `int8`) e `uv`.

## Estrutura

```text
fast_whisper/
├── midias/          # áudios de entrada (.m4a, .mp3, .wav, .ogg, .flac, .aac, .wma, .opus)
├── transcricoes/    # .md gerados e erros.log (se houver falha)
├── models/medium/   # arquivos locais do modelo (config.json, model.bin, tokenizer.json, vocabulary.txt)
├── .gitignore
├── main.py
└── pyproject.toml
```

## Como usar

1. Coloque os arquivos do modelo em `models/medium/`.
2. Coloque os áudios em `midias/`.
3. Execute:

```powershell
uv run main.py
```

Cada áudio gera `transcricoes/<nome>.md` com *flush* por segmento. Arquivos já transcritos são pulados automaticamente, e falhas por áudio vão para `transcricoes/erros.log`.

## Observações

- `BASE_DIR` é detectado automaticamente a partir de `main.py`.
- `HF_HUB_OFFLINE=1` e `local_files_only=True` evitam consultas ao Hugging Face.
- `midias/`, `transcricoes/`, `models/`, `.venv/` e `__pycache__/` estão no `.gitignore`.
- Se `faster-whisper` 1.2.1 e `av` 19.1.0 dispararem `TypeError: open() got an unexpected keyword argument 'metadata_errors'`, fixe uma versão compatível de `av` (ex.: `uv add "av<16"`) ou decodifique o áudio fora do `faster-whisper`.