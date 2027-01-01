# Transcrição de áudio offline em lote com `faster-whisper` (`medium`, `cpu`, `int8`) e `uv`.

## Estrutura

```text
fast_whisper/
├── models/medium/   # arquivos locais do modelo (config.json, model.bin, tokenizer.json, vocabulary.txt)
├── .gitignore
├── remover_tempos.py     # remove as marcações de tempo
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

Durante a transcrição, o arquivo se chama `<nome>.md.parcial` e só vira `.md` ao terminar. Se for interrompida, é refeita do início na próxima execução. Mídias com o mesmo nome e extensões diferentes geram `<nome>.md` e `<nome>_<extensão>.md`.

## Remover as marcações de tempo

As transcrições já saem com o tempo em minutos e segundos (`[00:59 -> 01:15]`). Para gerar uma cópia sem as marcações:

```powershell
uv run remover_tempos.py                                                              # pergunta o caminho
uv run remover_tempos.py "C:\Users\pimentel\Desktop\meus_scripts\saida\arquivo.md"
```

O original não é alterado: o resultado vai para `<nome>_limpo.md`, na mesma pasta.

## Extensões suportadas

- **Áudio:** `.aac`, `.aiff`, `.amr`, `.ape`, `.asf`, `.flac`, `.m4a`, `.m4b`, `.mp2`, `.mp3`, `.mpc`, `.oga`, `.ogg`, `.opus`, `.ra`, `.wav`, `.wave`, `.wma`, `.wv`
- **Vídeo / contêineres com áudio:** `.avi`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpeg`, `.mpg`, `.ts`, `.vob`, `.webm`, `.wmv`

## Observações

- `BASE_DIR` é detectado automaticamente a partir de `main.py`.
- `HF_HUB_OFFLINE=1` e `local_files_only=True` evitam consultas ao Hugging Face.
- `models/`, `.venv/` e `__pycache__/` estão no `.gitignore`.
- Se `faster-whisper` 1.2.1 e `av` 19.1.0 dispararem `TypeError: open() got an unexpected keyword argument 'metadata_errors'`, fixe uma versão compatível de `av` (ex.: `uv add "av<16"`) ou decodifique o áudio fora do `faster-whisper`.