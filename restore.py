"""Restore portable agent files with Python 3.9+."""
import argparse, hashlib, zipfile
from pathlib import Path
base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--apply', action='store_true', help='写入缺少的文件')
parser.add_argument('--home', type=Path, default=Path.home())
parser.add_argument('--projects', type=Path, help='仅恢复项目资料到指定目录')
parser.add_argument('--extras', action='store_true', help='同时恢复 Cursor 规则和 Gemini 指令')
args = parser.parse_args()
root = (args.projects or args.home).expanduser().resolve()
bundle = 'projects' if args.projects else 'global'
archive = base / (bundle + '.zip')
checks = {name:sha for sha,name in (line.split() for line in (base/'SHA256SUMS').read_text().splitlines())}
if hashlib.sha256(archive.read_bytes()).hexdigest() != checks[archive.name]:
    raise SystemExit('校验失败')
written = skipped = 0
with zipfile.ZipFile(archive) as z:
    for info in z.infolist():
        path = Path(info.filename)
        if path.is_absolute() or '..' in path.parts:
            raise SystemExit('异常路径')
        if not args.projects and not args.extras and path.parts[0] not in ('.codex','.agents'):
            continue
        dest = root/path
        if dest.resolve() != dest or dest.exists() or dest.is_symlink():
            skipped += 1
            continue
        data = z.read(info)
        if path.suffix != '.png':
            data = data.replace(b'{{HOME}}',str(args.home.expanduser().resolve()).encode())
        if args.apply:
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as stream:
                stream.write(data)
            dest.chmod(0o700 if (info.external_attr >> 16) & 0o111 else 0o600)
        written += 1
print('已写入' if args.apply else '预计写入',written,'个文件，跳过',skipped,'个文件。目标目录',root)
