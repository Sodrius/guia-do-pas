"""Baixa PDFs grandes da UPE por intervalos retomáveis e valida o resultado."""
from __future__ import annotations

import argparse
import concurrent.futures
import math
import time
import urllib.request
from pathlib import Path


def valid_pdf(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as f:
        if f.read(4) != b"%PDF":
            return False
        f.seek(max(0, path.stat().st_size - 1024))
        return b"%%EOF" in f.read()


def remote_size(url: str) -> int:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        return int(response.headers["Content-Length"])


def fetch_chunk(url: str, chunk_path: Path, start: int, end: int) -> Path:
    expected = end - start + 1
    if chunk_path.exists() and chunk_path.stat().st_size == expected:
        return chunk_path
    for attempt in range(12):
        try:
            req = urllib.request.Request(
                url,
                headers={"Range": f"bytes={start}-{end}", "User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=120) as response:
                data = response.read()
            if len(data) != expected:
                raise IOError(f"intervalo {start}-{end}: esperado {expected}, recebido {len(data)}")
            chunk_path.write_bytes(data)
            return chunk_path
        except Exception:
            if attempt == 11:
                raise
            time.sleep(min(2 + attempt, 10))
    raise RuntimeError("tentativas esgotadas")


def download(url: str, output: Path, chunk_size: int = 512 * 1024, workers: int = 12):
    if valid_pdf(output):
        print(f"já válido: {output}")
        return
    total = remote_size(url)
    chunk_dir = output.with_suffix(output.suffix + ".ranges")
    chunk_dir.mkdir(parents=True, exist_ok=True)
    ranges = []
    for index, start in enumerate(range(0, total, chunk_size)):
        end = min(total - 1, start + chunk_size - 1)
        ranges.append((index, start, end, chunk_dir / f"{index:05d}.chunk"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(fetch_chunk, url, path, start, end) for _, start, end, path in ranges]
        for done, future in enumerate(concurrent.futures.as_completed(futures), start=1):
            future.result()
            if done % 10 == 0 or done == len(futures):
                print(f"{output.name}: {done}/{len(futures)} blocos")
    temporary = output.with_suffix(output.suffix + ".download")
    with temporary.open("wb") as target:
        for index, _, _, path in ranges:
            target.write(path.read_bytes())
    if temporary.stat().st_size != total or not valid_pdf(temporary):
        raise RuntimeError(f"arquivo final inválido: {temporary}")
    temporary.replace(output)
    print(f"concluído: {output} ({total} bytes, {math.ceil(total / 1048576)} MiB)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    download(args.url, args.output, workers=args.workers)


if __name__ == "__main__":
    main()
