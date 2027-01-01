"""Remove as marcações de tempo de uma transcrição gerada por main.py.

Uso:
    python remover_tempos.py                    (pergunta o caminho)
    python remover_tempos.py caminho/aula.md

O arquivo original não é alterado: o resultado vai para <nome>_limpo.md,
na mesma pasta.
"""
import argparse
import re
from pathlib import Path

# Ex.: "[00:12 -> 01:15] texto" (aceita também o antigo "[12.34s -> 75.60s]")
TEMPO = r"(?:\d+:\d{2}|\d+(?:\.\d+)?s)"
MARCACAO = re.compile(rf"^\[{TEMPO} -> {TEMPO}\][ \t]*", re.MULTILINE)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Remove as marcações de tempo de uma transcrição."
    )
    parser.add_argument("caminho", nargs="?", help="arquivo da transcrição (.md)")
    args = parser.parse_args()

    # O strip remove as aspas de "Copiar como caminho" do Windows.
    caminho = args.caminho or input("Caminho da transcrição: ")
    entrada = Path(caminho.strip().strip('"'))
    if not entrada.is_file():
        raise SystemExit(f"Arquivo não encontrado: {entrada}")

    resultado, total = MARCACAO.subn("", entrada.read_text(encoding="utf-8"))
    if total == 0:
        raise SystemExit("Nenhuma marcação de tempo encontrada; nada foi salvo.")

    saida = entrada.with_name(f"{entrada.stem}_limpo{entrada.suffix}")
    if saida.exists():
        resposta = input(f"{saida} já existe. Sobrescrever? [s/N] ")
        if resposta.strip().lower() not in ("s", "sim"):
            raise SystemExit("Cancelado; nada foi salvo.")

    saida.write_text(resultado, encoding="utf-8")
    print(f"{total} segmentos processados. Salvo em: {saida}")


if __name__ == "__main__":
    main()
