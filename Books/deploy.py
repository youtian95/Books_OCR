# 发布电子标准站点。在 Books 运行 uv run --locked python deploy.py，读取配置和书稿，严格构建并将 site 镜像同步到线上 index 目录，不创建备份。
import hashlib
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REMOTE = 'root@youtian95.cn'
ROOT = '/opt/1panel/www/sites/standards.youtian95.cn'
OPTIONS = ['-i', 'C:/Users/youti/.ssh/id_ed25519_1panel', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15']
SITE = Path('site')


def publish():
    """上传完整站点，校验后镜像同步，最后检查差异并自动清理临时目录。"""
    # 只有完整构建的站点才能作为镜像源。
    if not (SITE / 'index.html').is_file():
        raise RuntimeError('缺少站点首页，停止发布')
    with tempfile.TemporaryFile() as archive:
        # 打包整个目录，包含隐藏文件和空目录。
        with tarfile.open(fileobj=archive, mode='w:gz') as package:
            package.add(SITE, arcname='site')
        archive.seek(0)
        digest = hashlib.file_digest(archive, 'sha256').hexdigest()
        archive.seek(0)

        # 临时文件位于网站目录之外。仅在上传和解压成功后清理线上多余文件。
        command = f"""
set -eu
cd {ROOT}
test -d index && test ! -L index || exit 1
work=$(mktemp -d .mirror-XXXXXXXX)
trap 'rm -rf -- "$work"' EXIT
cat > "$work/site.tar.gz"
echo "{digest}  $work/site.tar.gz" | sha256sum -c -
tar -xzf "$work/site.tar.gz" -C "$work"
test -s "$work/site/index.html"
chmod -R u=rwX,go=rX "$work/site"
rsync -rci --delay-updates --delete-delay "$work/site/" index/
diff -qr "$work/site" index
"""
        subprocess.run(['ssh', *OPTIONS, REMOTE, command], stdin=archive, check=True)


def main():
    """先执行严格构建，再发布并校验线上镜像。"""
    os.chdir(Path(__file__).resolve().parent)
    subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--strict'], check=True)
    publish()
    print('镜像部署完成，线上目录与本地构建结果一致。')


if __name__ == '__main__':
    main()
