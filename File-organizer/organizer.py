import argparse
from pathlib import Path

CATEGORIES = {'.pdf': 'documents', '.txt': 'documents', '.docx': 'documents',
              '.jpg': 'images', '.jpeg': 'images', '.png': 'images',
              '.csv': 'data', '.xlsx': 'data','.mp3':'musics','.wav':'musics', '.zip': 'archives', '.mp4':'videos', '.mkv':'videos'}


def organize(folder: Path, apply: bool = False):
    folder = folder.resolve(strict=True)
    if not folder.is_dir():
        raise ValueError('Expected a directory')
    reserved = set()
    moves = []
    for source in sorted(folder.iterdir()):
        if source.is_symlink() or not source.is_file() or source.name.startswith('.'):
            continue
        category = CATEGORIES.get(source.suffix.lower(), 'other')
        target_dir = folder / category
        if target_dir.is_symlink() or (target_dir.exists() and not target_dir.is_dir()):
            raise ValueError(f'Unsafe category directory: {target_dir}')
        target = target_dir / source.name
        counter = 1
        while target.exists() or target.is_symlink() or target in reserved:
            target = target_dir / f'{source.stem}_{counter}{source.suffix}'
            counter += 1
        reserved.add(target)
        moves.append((source, target))
    if apply:
        for source, target in moves:
            target.parent.mkdir(exist_ok=True)
            # Exclusive creation prevents accidental overwrites.
            with source.open('rb') as src, target.open('xb') as dst:
                import shutil
                shutil.copyfileobj(src, dst)
            source.unlink()
    return moves


def main():
    parser = argparse.ArgumentParser(description='Organize files by extension')
    parser.add_argument('folder', type=Path)
    parser.add_argument('--apply', action='store_true', help='Actually move files')
    args = parser.parse_args()
    for source, target in organize(args.folder, args.apply):
        print(f'{source.name} -> {target.parent.name}/{target.name}')
    print('Done.' if args.apply else 'Preview only. Use --apply to move files.')


if __name__ == '__main__':
    main()
