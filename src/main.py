import argparse, json
from pathlib import Path


def load_cfg():
    p = Path('config/local.json')
    if not p.exists():
        p = Path('config/config.example.json')
    return json.loads(p.read_text(encoding='utf-8'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['paper','live'], default='paper')
    args = ap.parse_args()

    cfg = load_cfg()
    print({'status': 'ok', 'mode': args.mode, 'project': cfg.get('project', {}).get('name')})


if __name__ == '__main__':
    main()
