# -*- coding: utf-8 -*-
import argparse
from src.sources import FEEDS
from src.fetch import fetch_entries
from src.normalize import normalize, dedupe
from src.save import save_csv, save_json

def parse_args():
    p = argparse.ArgumentParser(description="Automacao de noticias de IA (RSS).")
    p.add_argument("--format", choices=["print","csv","json"], default="print")
    p.add_argument("--out", type=str, default="")
    return p.parse_args()

def main():
    args = parse_args()
    items = fetch_entries(FEEDS)
    items = normalize(items)
    items = dedupe(items)

    if args.format == "print":
        print(f"[RESULT] itens: {len(items)}")
    elif args.format == "csv":
        if not args.out: raise SystemExit("--out é obrigatório")
        save_csv(items, args.out); print(f"CSV salvo em: {args.out}")
    elif args.format == "json":
        if not args.out: raise SystemExit("--out é obrigatório")
        save_json(items, args.out); print(f"JSON salvo em: {args.out}")

if __name__ == "__main__":
    main()
