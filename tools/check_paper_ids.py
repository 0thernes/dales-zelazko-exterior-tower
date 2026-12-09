"""Read immutable Git objects and check their SWHIDs, traversing the raw trees."""
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
from urllib.parse import quote

REPO = Path(__file__).resolve().parents[1]
RECORD = REPO / "evidence" / "paper-identifiers.json"
REV = "1f84e56b95964eafd3dbbc6ae539bcdb39f08a11"
ORIGIN = "https://github.com/0thernes/dales-zelazko-exterior-tower"
PAPERS = ["quiver-dichotomy", "infinite-quiver-identities", "locally-graded-quivers",
          "regular-monomial-embeddings", "pi-maximal-ideals"]


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", "--no-optional-locks", "-C", str(REPO), *args])


def object_bytes(kind, oid):
    data = git("cat-file", kind, oid)
    header = f"{kind} {len(data)}\0".encode("ascii")
    if sha1(header + data).hexdigest() != oid:
        raise ValueError(f"Object hash mismatch: {oid}")
    return data


def children(oid):
    data = object_bytes("tree", oid)
    entries = {}
    pos = 0
    while pos < len(data):
        end = data.index(b"\0", pos)
        mode, name = data[pos:end].split(b" ", 1)
        entries[name.decode("utf-8")] = (mode.decode("ascii"), data[end+1:end+21].hex())
        pos = end + 21
    return entries


def manifest():
    commit = object_bytes("commit", REV)
    tree_line = commit.split(b"\n", 1)[0].decode("ascii")
    if not tree_line.startswith("tree "):
        raise ValueError("Missing root tree in commit")
    root = tree_line.removeprefix("tree ")
    mode, papers = children(root)["paper"]
    if mode != "40000":
        raise ValueError("Expected a paper directory")
    entries = children(papers)
    records = []
    for stem in PAPERS:
        for ext in ("pdf", "tex"):
            filename = f"{stem}.{ext}"
            path = f"paper/{filename}"
            mode, oid = entries[filename]
            if mode != "100644":
                raise ValueError(f"Unexpected file mode for {filename}")
            data = object_bytes("blob", oid)
            if git("rev-parse", f"{REV}:{path}").decode().strip() != oid:
                raise ValueError(f"Blob lookup disagrees for {path}")
            sid = "swh:1:cnt:" + oid
            records.append(dict(path=path, size=len(data), sha256=sha256(data).hexdigest(),
                                swhid=sid, qualified_swhid=sid + f";origin={ORIGIN};anchor=swh:1:rev:{REV};path=/{path}",
                                source_url=f"{ORIGIN}/blob/{REV}/{quote(path)}"))
    return dict(revision="swh:1:rev:" + REV, directory="swh:1:dir:" + root,
                paper_directory="swh:1:dir:" + papers, origin=ORIGIN,
                v040_revision=git("rev-parse", "v0.4.0^{commit}").decode().strip(), files=records)


if __name__ == "__main__":
    expected = json.loads(RECORD.read_text(encoding="utf8"))
    if manifest() != expected:
        raise SystemExit("Published identifier record differs from the Git objects.")
    print("Matched the revision, two directory SWHIDs and all ten PDF and TeX fingerprints.")
