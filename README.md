# Transcrição de áudio offline em lote com `faster-whisper` (`medium`, `cpu`, `int8`) e `uv`.

## Estrutura

```text
fast_whisper/
├── models/medium/   # arquivos locais do modelo (config.json, model.bin, tokenizer.json, vocabulary.txt)
├── .gitignore
├── formatar.py     # formata ou remove as marcações de tempo
├── main.py
└── pyproject.toml
```

As pastas de trabalho ficam fora do projeto, em `C:\Users\pimentel\Desktop\meus_scripts`:

- `entrada\`: arquivos de entrada (áudio e vídeo/contêineres com áudio).
- `saida\`: `.md` gerados e `erros.log` (se houver falha).

Para usar outras pastas, altere `PASTA_TRABALHO` em `main.py`.

## Como usar

1. Coloque os arquivos do modelo em `models/medium/`.
2. Coloque os arquivos de mídia em `entrada\`.
3. Execute:

```powershell
uv run main.py
```

Cada arquivo gera `saida\<nome>.md` com *flush* por segmento. Arquivos já transcritos são pulados automaticamente, e falhas por arquivo vão para `saida\erros.log`.

## Formatar ou limpar uma transcrição

O `formatar.py` converte as marcações de tempo para minutos e segundos ou as remove:

```powershell
uv run formatar.py                                          # pergunta o caminho e o modo
uv run formatar.py "C:\Users\pimentel\Desktop\meus_scripts\saida\arquivo.md" --modo tempo   # [59.99s -> 75.60s] vira [00:59 -> 01:15]
uv run formatar.py "C:\Users\pimentel\Desktop\meus_scripts\saida\arquivo.md" --modo limpo   # remove as marcações
```

O original não é alterado: o resultado vai para `<nome>_tempo.md` ou `<nome>_limpo.md`, na mesma pasta. Use sempre a transcrição original como entrada, pois as marcações já convertidas para `MM:SS` não são reconhecidas.

## Extensões suportadas

- **Áudio:** `.aac`, `.aiff`, `.amr`, `.ape`, `.asf`, `.flac`, `.m4a`, `.m4b`, `.mp2`, `.mp3`, `.mpc`, `.oga`, `.ogg`, `.opus`, `.ra`, `.wav`, `.wave`, `.wma`, `.wv`
- **Vídeo / contêineres com áudio:** `.avi`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpeg`, `.mpg`, `.ts`, `.vob`, `.webm`, `.wmv`

## Observações

- `BASE_DIR` é detectado automaticamente a partir de `main.py`.
- `HF_HUB_OFFLINE=1` e `local_files_only=True` evitam consultas ao Hugging Face.
- `models/`, `.venv/` e `__pycache__/` estão no `.gitignore`.
- Se `faster-whisper` 1.2.1 e `av` 19.1.0 dispararem `TypeError: open() got an unexpected keyword argument 'metadata_errors'`, fixe uma versão compatível de `av` (ex.: `uv add "av<16"`) ou decodifique o áudio fora do `faster-whisper`.