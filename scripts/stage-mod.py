#!/usr/bin/env python3
"""Safely validate/stage a user-downloaded ZIP or folder.

Local desktop helper only; it does not bypass Android scoped storage.
"""
from __future__ import annotations
import argparse, os, re, shutil, stat, sys, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ALLOWED={".dat",".ide",".ipl",".dff",".col",".ifp",".rrr",".png",".txd",".fxp",".fxt",".ini",".txt",".mp3",".wav"}
MAX_FILES=10000
MAX_TOTAL=750*1024*1024
MAX_FILE=250*1024*1024
SAFE_ID=re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")

class StageError(Exception): pass

def safe_path(raw: str) -> PurePosixPath:
    normal=raw.replace("\\","/")
    parts=normal.rstrip("/").split("/")
    if not normal or normal.startswith("/") or any(p in ("",".","..") for p in parts):
        raise StageError("unsafe archive path: "+raw)
    if ":" in parts[0]: raise StageError("drive-qualified path rejected: "+raw)
    return PurePosixPath(*parts)

def validate_file(path: PurePosixPath) -> None:
    suffix=Path(path.name).suffix.lower()
    if suffix not in ALLOWED: raise StageError("unsupported file type: "+path.as_posix())

def copy_checked(stream,destination: Path,expected: int) -> None:
    if expected>MAX_FILE: raise StageError("single file exceeds size limit")
    destination.parent.mkdir(parents=True,exist_ok=True)
    written=0
    with destination.open("xb") as output:
        while True:
            chunk=stream.read(1024*1024)
            if not chunk: break
            written+=len(chunk)
            if written>MAX_FILE: raise StageError("single file exceeded limit")
            output.write(chunk)
    if written!=expected: raise StageError("extracted file size mismatch")

def extract_zip(source: Path,stage: Path) -> tuple[int,int]:
    count=total=0
    with zipfile.ZipFile(source) as archive:
        entries=archive.infolist()
        if len(entries)>MAX_FILES: raise StageError("archive has too many entries")
        for info in entries:
            rel=safe_path(info.filename)
            mode=info.external_attr>>16
            if stat.S_ISLNK(mode): raise StageError("symbolic link rejected: "+info.filename)
            if info.is_dir():
                (stage/Path(*rel.parts)).mkdir(parents=True,exist_ok=True)
                continue
            validate_file(rel)
            count+=1
            total+=info.file_size
            if count>MAX_FILES or total>MAX_TOTAL: raise StageError("archive exceeds limits")
            with archive.open(info,"r") as stream:
                copy_checked(stream,stage/Path(*rel.parts),info.file_size)
    return count,total

def copy_folder(source: Path,stage: Path) -> tuple[int,int]:
    count=total=0
    for root,dirs,names in os.walk(source,topdown=True,followlinks=False):
        base=Path(root)
        for name in list(dirs):
            if (base/name).is_symlink(): raise StageError("symlink directory rejected")
        for name in names:
            src=base/name
            if src.is_symlink() or not src.is_file(): raise StageError("non-regular file rejected: "+str(src))
            rel=PurePosixPath(src.relative_to(source).as_posix())
            validate_file(rel)
            size=src.stat().st_size
            count+=1
            total+=size
            if count>MAX_FILES or size>MAX_FILE or total>MAX_TOTAL: raise StageError("folder exceeds limits")
            dst=stage/Path(*rel.parts)
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(src,dst)
    return count,total

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path,help="user-downloaded ZIP or extracted mod folder")
    parser.add_argument("--target",required=True,type=Path,help="existing AML mods directory")
    parser.add_argument("--id",required=True,help="safe mod folder name")
    parser.add_argument("--apply",action="store_true",help="write files; default is dry-run")
    parser.add_argument("--replace",action="store_true",help="back up and replace an existing mod")
    args=parser.parse_args()
    if not SAFE_ID.fullmatch(args.id):
        parser.error("--id must start with a-z/0-9 and use lowercase letters, digits, dot, underscore or hyphen")
    if args.replace and not args.apply: parser.error("--replace requires --apply")
    source=args.source.expanduser().resolve()
    if not source.exists(): parser.error("source does not exist")
    if source.is_file() and source.suffix.lower()!=".zip": parser.error("only ZIP archives or folders are supported")
    if not source.is_file() and not source.is_dir(): parser.error("source must be a ZIP or folder")
    target=args.target.expanduser().resolve()
    final=target/args.id
    if final.is_symlink(): parser.error("destination must not be a symlink")
    if final.exists() and not args.replace: parser.error("destination exists; choose another ID or --replace")
    if args.apply:
        target.mkdir(parents=True,exist_ok=True)
        temp_parent=target
    else: temp_parent=None
    with tempfile.TemporaryDirectory(prefix="mod-stage-",dir=temp_parent) as temp:
        stage=Path(temp)/args.id
        stage.mkdir()
        try:
            count,total=extract_zip(source,stage) if source.is_file() else copy_folder(source,stage)
            if count==0: raise StageError("no supported asset files were found")
            print(f"Validated {count} files ({total/(1024*1024):.2f} MiB).")
            if not args.apply:
                print("Dry run only. Use --apply to copy into the target mods folder.")
                return 0
            backup=None
            if final.exists():
                backup_root=target/".backups"/args.id
                backup_root.mkdir(parents=True,exist_ok=True)
                stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                backup=backup_root/stamp
                if backup.exists(): raise StageError("backup destination already exists")
                os.replace(final,backup)
            try: os.replace(stage,final)
            except Exception:
                if backup and backup.exists() and not final.exists(): os.replace(backup,final)
                raise
            print("Staged at: "+str(final))
            if backup: print("Previous folder backed up at: "+str(backup))
            return 0
        except (OSError,zipfile.BadZipFile,RuntimeError,StageError) as exc:
            print("Import failed: "+str(exc),file=sys.stderr)
            return 2

if __name__=="__main__":
    raise SystemExit(main())
