"""Formata ou remove as marcações de tempo de uma transcrição gerada por main.py.

Uso:
    python formatar.py                              (pergunta o caminho e o modo)
    python formatar.py transcricoes/aula.md --modo tempo
    python formatar.py transcricoes/aula.md --modo limpo

O arquivo original não é alterado: o resultado vai para <nome>_tempo.md ou
<nome>_limpo.md, na mesma pasta.
"""
import argparse
import re
from pathlib import Path

# Ex.: "[12.34s -> 75.60s] texto"
MARCACAO = re.compile(r"^\[(\d+(?:\.\d+)?)s -> (\d+(?:\.\d+)?)s\][ \t]*", re.MULTILINE)


def mm_ss(segundos: str) -> str:
    """Converte segundos em MM:SS, descartando a fração (75.60 -> 01:15)."""
    minutos, resto = divmod(int(float(segundos)), 60)
    return f"{minutos:02d}:{resto:02d}"


def formatar(texto: str, modo: str) -> tuple[str, int]:
    """Devolve o texto convertido e a quantidade de marcações encontradas."""
    if modo == "limpo":
        return MARCACAO.subn("", texto)
    return MARCACAO.subn(lambda m: f"[{mm_ss(m[1])} -> {mm_ss(m[2])}] ", texto)


def perguntar_modo() -> str:
    opcoes = {"1": "tempo", "2": "limpo"}
    print("1 - Formatar tempo em minutos e segundos (MM:SS)")
    print("2 - Remover marcações de tempo")
    while (escolha := input("Opção: ").strip()) not in opcoes:
        print("Digite 1 ou 2.")
    return opcoes[escolha]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Formata ou remove as marcações de tempo de uma transcrição."
    )
    parser.add_argument("caminho", nargs="?", help="arquivo da transcrição (.md)")
    parser.add_argument(
        "-m", "--modo", choices=("tempo", "limpo"),
        help="tempo: converte para MM:SS; limpo: remove as marcações",
    )
    args = parser.parse_args()

    # O strip remove as aspas de "Copiar como caminho" do Windows.
    caminho = args.caminho or input("Caminho da transcrição: ")
    entrada = Path(caminho.strip().strip('"'))
    if not entrada.is_file():
        raise SystemExit(f"Arquivo não encontrado: {entrada}")

    modo = args.modo or perguntar_modo()
    resultado, total = formatar(entrada.read_text(encoding="utf-8"), modo)
    if total == 0:
        raise SystemExit("Nenhuma marcação de tempo encontrada; nada foi salvo.")

    saida = entrada.with_name(f"{entrada.stem}_{modo}{entrada.suffix}")
    if saida.exists():
        resposta = input(f"{saida} já existe. Sobrescrever? [s/N] ")
        if resposta.strip().lower() not in ("s", "sim"):
            raise SystemExit("Cancelado; nada foi salvo.")

    saida.write_text(resultado, encoding="utf-8")
    print(f"{total} segmentos processados. Salvo em: {saida}")


if __name__ == "__main__":
    main()
