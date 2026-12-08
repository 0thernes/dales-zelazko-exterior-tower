"""Compare downloaded research release assets with a trusted manifest and Git revision."""

import argparse
import hashlib
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "adf7b6e818fb019e15e4b1148a9f7433ab6781fb"
PREFIX = "dales-zelazko-exterior-tower-0.1.0/"

# GitHub release 474396147 reports this digest for its uploaded checksum manifest.
MANIFEST_SHA256 = "141c0c033ee0e16e8f61830674efad7f46c8c0964600a3aa0a1296ee44cccc89"



def git(*args, data=None):
    return subprocess.run(
        ["git", "--no-replace-objects", "-C", str(ROOT), *args],
        input=data,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout


def read_blobs(commit=COMMIT):
    entries = git("ls-tree", "-rz", "--full-tree", commit).split(b"\0")
    indexed = {}
    for entry in entries[:-1]:
        fields, path = entry.split(b"\t", 1)
        mode, kind, oid = fields.split()
        if mode != b"100644" or kind != b"blob":
            raise ValueError(f"unexpected Git entry type for {path!r}")
        indexed[path.decode("utf-8")] = oid
    objects = io.BytesIO(
        git("cat-file", "--batch", data=b"\n".join(indexed.values()) + b"\n")
    )
    blobs = {}
    for path, oid in indexed.items():
        actual, kind, length = objects.readline().split()
        if actual != oid or kind != b"blob":
            raise ValueError(f"unexpected Git response for {path}")
        blobs[path] = objects.read(int(length))
        if objects.read(1) != b"\n":
            raise ValueError(f"incomplete Git blob for {path}")
    return blobs


def check_archive(payload, blobs, commit=COMMIT, prefix=PREFIX):
    files = {prefix + path for path in blobs}
    folders = {prefix}
    for path in files:
        folders.update(path[: i + 1] for i, c in enumerate(path) if c == "/")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        if archive.comment != commit.encode("ascii"):
            raise ValueError("ZIP commit comment differs from the published revision")
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != files | folders:
            raise ValueError("unexpected, duplicate or missing ZIP entries")
        for name in folders:
            if archive.read(name):
                raise ValueError(f"unexpected directory data in {name}")
        for path, original in blobs.items():
            if archive.read(prefix + path) != original:
                raise ValueError(f"ZIP differs from the Git blob for {path}")
    return len(folders)


def check_release(directory, version="0.1.0", commit=COMMIT, manifest_sha256=MANIFEST_SHA256):
    manifest = (directory / "SHA256SUMS.txt").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != manifest_sha256:
        raise ValueError("SHA256SUMS.txt differs from the published manifest")
    hashes = {}
    for line in manifest.decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([\w.-]+)", line)
        if not match or match[2] in hashes:
            raise ValueError("invalid or duplicate manifest entry")
        hashes[match[2]] = match[1]
    blobs = read_blobs(commit)
    pdf_paths = [path for path in blobs if path.endswith(".pdf")]
    papers = {Path(path).name: path for path in pdf_paths}
    if len(papers) != len(pdf_paths):
        raise ValueError("release PDFs must have distinct asset names")
    prefix = f"dales-zelazko-exterior-tower-{version}/"
    archive_name = prefix[:-1] + ".zip"
    if set(hashes) != {archive_name, *papers}:
        raise ValueError("unexpected or missing manifest entries")
    payloads = {}
    for name, digest in hashes.items():
        payloads[name] = (directory / name).read_bytes()
        if hashlib.sha256(payloads[name]).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch for {name}")
    directories = check_archive(payloads[archive_name], blobs, commit, prefix)
    for name, path in papers.items():
        if payloads[name] != blobs[path]:
            raise ValueError(f"standalone {name} differs from Git blob {path}")
    return len(blobs), sum(map(len, blobs.values())), directories


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", type=Path, help="folder containing the downloaded release assets"
    )
    parser.add_argument("--tag", help="release tag vMAJOR.MINOR.PATCH (default: frozen v0.1.0)")
    parser.add_argument("--manifest-sha256", help="independent SHA-256 digest of SHA256SUMS.txt")
    args = parser.parse_args()
    if bool(args.tag) != bool(args.manifest_sha256):
        parser.error("--tag and --manifest-sha256 must be provided together")
    if args.tag and (not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", args.tag)
                     or not re.fullmatch(r"[0-9a-fA-F]{64}", args.manifest_sha256)):
        parser.error("invalid release tag or SHA-256")
    try:
        if args.tag:
            version = args.tag[1:]
            commit = git("rev-parse", "--verify", f"refs/tags/{args.tag}^{{commit}}").decode().strip()
            digest = args.manifest_sha256.lower()
        else:
            version, commit, digest = "0.1.0", COMMIT, MANIFEST_SHA256
        files, size, directories = check_release(args.directory, version, commit, digest)
    except (
        OSError,
        ValueError,
        subprocess.CalledProcessError,
        zipfile.BadZipFile,
    ) as exc:
        parser.exit(1, f"release check failed: {exc}\n")
    print(f"v{version} {commit}")
    print(
        f"Matched {files} Git blobs ({size} bytes), {directories} ZIP directory entries,"
    )
    print("all standalone PDFs and the published SHA-256 manifest.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
