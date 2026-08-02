from __future__ import annotations

import argparse
from pathlib import Path

import fitz


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("paginas", nargs="+", type=int, help="Páginas numeradas a partir de 1")
    args = parser.parse_args()

    args.saida.mkdir(parents=True, exist_ok=True)
    document = fitz.open(args.pdf)
    matrix = fitz.Matrix(1.5, 1.5)
    for page_number in args.paginas:
        page = document[page_number - 1]
        pixmap = page.get_pixmap(matrix=matrix, alpha=False)
        output = args.saida / f"pagina_{page_number:03d}.png"
        pixmap.save(output)
        print(output)


if __name__ == "__main__":
    main()
