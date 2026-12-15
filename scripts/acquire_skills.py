#!/usr/bin/env python3
"""Safely acquire portable Agent Skills from public GitHub repositories.

Fetch stores an untrusted skill in a review bundle. Install copies only validated
skill files into a documented agent discovery directory. No downloaded code runs.
"""
import argparse, base64, hashlib, json, os, re, shutil, sys, tempfile, urllib.error, urllib.parse, urllib.request
from pathlib import Path, PurePosixPath

MAX_FILES, MAX_FILE_BYTES, MAX_TOTAL_BYTES = 100, 1_000_000, 10_000_000
USER_AGENTS = {"codex": ".agents/skills", "claude": ".claude/skills", "copilot": ".copilot/skills", "opencode": ".agents/skills", "gemini": ".agents/skills"}
PROJECT_AGENTS = {"codex": ".agents/skills", "claude": ".claude/skills", "copilot": ".github/skills", "opencode": ".agents/skills", "gemini": ".agents/skills"}
ALLOWED_TOP_LEVEL = {"SKILL.md", "scripts", "references", "assets", "LICENSE", "LICENSE.txt", "LICENSE.md", "NOTICE", "UPSTREAM_LICENSE.txt"}

class AcquisitionError(Exception):
    pass

def github_json(url):
    request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "Motion-VFX-Skill-Library/0.1"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise AcquisitionError(f"GitHub returned HTTP {response.status} for {url}")
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise AcquisitionError(f"GitHub resource not found: {url}") from exc
        if exc.code == 403:
            raise AcquisitionError("GitHub API rate limit or access restriction; retry later.") from exc
        raise AcquisitionError(f"GitHub HTTP error {exc.code} for {url}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise AcquisitionError(f"Unable to retrieve GitHub metadata: {exc}") from exc

def parse_source_url(url, ref_override=None, path_override=None):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.netloc.lower() not in ("github.com", "www.github.com"):
        raise AcquisitionError("Only public https://github.com/{owner}/{repo} sources are supported.")
    parts = [urllib.parse.unquote(p) for p in parsed.path.strip("/").split("/") if p]
    if len(parts) < 2:
        raise AcquisitionError("Source URL must identify a GitHub owner and repository.")
    owner, repo = parts[0], parts[1]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", owner) or not re.fullmatch(r"[A-Za-z0-9_.-]+", repo):
        raise AcquisitionError("Invalid GitHub owner or repository name.")
    ref, source_path = ref_override, path_override
    if len(parts) >= 4 and parts[2] in ("tree", "blob"):
        if ref is None: ref = parts[3]
        if source_path is None:
            source_path = "/".join(parts[4:])
            if parts[2] == "blob" and PurePosixPath(source_path).name == "SKILL.md":
                source_path = str(PurePosixPath(source_path).parent)
                if source_path == ".": source_path = ""
    if source_path:
        normalized = PurePosixPath(source_path)
        if normalized.is_absolute() or any(p in ("", ".", "..") for p in normalized.parts):
            raise AcquisitionError("Skill path must be a safe repository-relative path.")
        source_path = str(normalized)
    return owner, repo, ref, source_path

def safe_relative_path(path):
    if not isinstance(path, str) or not path or "\\" in path:
        raise AcquisitionError(f"Unsafe repository path: {path!r}")
    p = PurePosixPath(path)
    if p.is_absolute() or any(part in ("", ".", "..") for part in p.parts):
        raise AcquisitionError(f"Unsafe repository path: {path!r}")
    if any(part.startswith(".") for part in p.parts):
        raise AcquisitionError(f"Hidden files/directories are not imported: {path}")
    if p.parts[0] not in ALLOWED_TOP_LEVEL:
        raise AcquisitionError(f"Unsupported skill content path: {path}")
    if len(p.parts) > 1 and p.parts[0] not in {"scripts", "references", "assets"}:
        raise AcquisitionError(f"Nested content is only allowed under scripts/, references/ or assets/: {path}")
    return str(p)

def parse_skill_md(text):
    if not text.startswith("---\n"): raise AcquisitionError("SKILL.md must begin with YAML frontmatter.")
    end = text.find("\n---", 4)
    if end < 0: raise AcquisitionError("SKILL.md frontmatter closing delimiter is missing.")
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"): continue
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if not match: raise AcquisitionError("Unsupported YAML frontmatter syntax; use simple key: value fields.")
        key, value = match.groups()
        if key in fields: raise AcquisitionError(f"Duplicate frontmatter field: {key}")
        fields[key] = value.strip().strip("\"'")
    name, description = fields.get("name", ""), fields.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise AcquisitionError("Skill name must be lowercase kebab-case, 1-64 characters.")
    if not description or len(description) > 1024 or "<" in description or ">" in description:
        raise AcquisitionError("Skill description must be 1-1024 characters and contain no angle-bracket tags.")
    return fields

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def fetch_skill(args):
    owner, repo, ref, source_path = parse_source_url(args.source, args.ref, args.skill_path)
    api = f"https://api.github.com/repos/{owner}/{repo}"
    repo_info = github_json(api)
    if repo_info.get("private") or repo_info.get("archived"):
        raise AcquisitionError("Private or archived repositories are not supported.")
    if not ref: ref = repo_info.get("default_branch")
    if not ref: raise AcquisitionError("Could not determine repository default branch.")
    resolved = github_json(f"{api}/commits/{urllib.parse.quote(ref, safe='')}")
    commit_sha = resolved.get("sha")
    tree_sha = resolved.get("commit", {}).get("tree", {}).get("sha")
    if not commit_sha or not tree_sha: raise AcquisitionError("Could not resolve source ref to a commit/tree.")
    tree = github_json(f"{api}/git/trees/{tree_sha}?recursive=1")
    if tree.get("truncated"): raise AcquisitionError("GitHub returned a truncated repository tree; use a smaller source repository.")
    entries = tree.get("tree", [])
    if source_path is None:
        skill_dirs = sorted({str(PurePosixPath(x["path"]).parent) for x in entries if x.get("type") == "blob" and PurePosixPath(x.get("path", "")).name == "SKILL.md"})
        if "" in skill_dirs: source_path = ""
        elif len(skill_dirs) == 1: source_path = skill_dirs[0]
        elif not skill_dirs: raise AcquisitionError("No SKILL.md was found. Supply --skill-path for the skill folder.")
        else: raise AcquisitionError("Multiple skills found. Supply --skill-path to choose one: " + ", ".join(skill_dirs[:20]))
    prefix = source_path + "/" if source_path else ""
    selected, root_license = [], None
    for item in entries:
        path = item.get("path", "")
        if path in ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING") and item.get("type") == "blob":
            root_license = item
        if not path.startswith(prefix): continue
        rel = path[len(prefix):]
        if not rel or item.get("type") == "tree": continue
        if not source_path and PurePosixPath(rel).parts[0] not in ALLOWED_TOP_LEVEL:
            continue
        if item.get("type") == "commit": raise AcquisitionError(f"Git submodules are not imported: {path}")
        if item.get("mode") == "120000": raise AcquisitionError(f"Symbolic links are not imported: {path}")
        rel = safe_relative_path(rel)
        if item.get("size", 0) > MAX_FILE_BYTES: raise AcquisitionError(f"File exceeds {MAX_FILE_BYTES} bytes: {path}")
        selected.append((rel, item))
    if len(selected) > MAX_FILES: raise AcquisitionError(f"Skill has more than {MAX_FILES} files; narrow the source.")
    if not any(rel == "SKILL.md" for rel, _ in selected): raise AcquisitionError("Selected source folder does not contain SKILL.md.")
    if sum(x.get("size", 0) for _, x in selected) > MAX_TOTAL_BYTES: raise AcquisitionError(f"Skill exceeds {MAX_TOTAL_BYTES} total bytes.")
    selected.sort(key=lambda pair: pair[0])
    out = Path(args.dest).expanduser().resolve()
    if out.exists(): raise AcquisitionError(f"Destination already exists: {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = Path(tempfile.mkdtemp(prefix=".skill-fetch-", dir=str(out.parent)))
    try:
        skill_root = temp / "skill"
        skill_root.mkdir()
        file_records = []
        for rel, item in selected:
            blob = github_json(f"{api}/git/blobs/{item['sha']}")
            if blob.get("encoding") != "base64": raise AcquisitionError(f"Unexpected blob encoding for {rel}")
            content = base64.b64decode(blob.get("content", ""), validate=False)
            if len(content) > MAX_FILE_BYTES: raise AcquisitionError(f"Downloaded file exceeds size limit: {rel}")
            target = skill_root.joinpath(*PurePosixPath(rel).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            file_records.append({"path": rel, "size": len(content), "sha256": sha256(content), "git_blob_sha": item["sha"]})
        fields = parse_skill_md((skill_root / "SKILL.md").read_text(encoding="utf-8"))
        skill_name = fields["name"]
        if source_path and PurePosixPath(source_path).name != skill_name:
            raise AcquisitionError("SKILL.md name must match its source folder name.")
        license_evidence = "frontmatter" if fields.get("license") else "unknown"
        if not fields.get("license") and any(r["path"] in ("LICENSE", "LICENSE.txt", "LICENSE.md") for r in file_records):
            license_evidence = "repository_root_license_file"
        if root_license and not any(r["path"].startswith("LICENSE") for r in file_records):
            license_blob = github_json(f"{api}/git/blobs/{root_license['sha']}")
            license_bytes = base64.b64decode(license_blob.get("content", ""), validate=False)
            if len(license_bytes) <= MAX_FILE_BYTES:
                (skill_root / "UPSTREAM_LICENSE.txt").write_bytes(license_bytes)
                file_records.append({"path": "UPSTREAM_LICENSE.txt", "size": len(license_bytes), "sha256": sha256(license_bytes), "git_blob_sha": root_license["sha"]})
                license_evidence = "repository_root_license_file"
        manifest = {"manifest_version":"1.0.0","source":f"https://github.com/{owner}/{repo}","source_path":source_path or ".","ref":ref,"commit":commit_sha,"skill_name":skill_name,"description":fields["description"],"frontmatter":fields,"license_evidence":license_evidence,"license_reviewed":False,"security_reviewed":False,"files":file_records,"acquired_at_utc":None,"trust":"untrusted_pending_review","execution_performed":False}
        (temp / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (temp / "REVIEW_REQUIRED.txt").write_text("UNTRUSTED SKILL BUNDLE. No code was executed.\nInspect SKILL.md, every script, references, assets, license, provenance and dependencies.\nOnly after review, run install with --license-reviewed --security-reviewed --apply.\n", encoding="utf-8")
        os.replace(temp, out)
    except Exception:
        shutil.rmtree(temp, ignore_errors=True)
        raise
    print(json.dumps({"status":"acquired_for_review","bundle":str(out),"skill_name":skill_name,"source_commit":commit_sha,"files":len(file_records),"license_evidence":license_evidence,"execution_performed":False}, indent=2))

def verify_bundle(bundle):
    bundle = Path(bundle).expanduser().resolve()
    manifest_path, skill_root = bundle / "manifest.json", bundle / "skill"
    if not manifest_path.is_file() or not skill_root.is_dir(): raise AcquisitionError("Bundle must contain manifest.json and skill/ directory.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("trust") != "untrusted_pending_review": raise AcquisitionError("Unexpected bundle trust state.")
    records = manifest.get("files")
    if not isinstance(records, list) or not records or len(records) > MAX_FILES + 1: raise AcquisitionError("Invalid bundle file manifest.")
    expected, total = set(), 0
    for record in records:
        rel = safe_relative_path(record.get("path"))
        if rel in expected: raise AcquisitionError(f"Duplicate file in manifest: {rel}")
        expected.add(rel)
        path = skill_root.joinpath(*PurePosixPath(rel).parts)
        if path.is_symlink() or not path.is_file(): raise AcquisitionError(f"Missing or unsafe bundle file: {rel}")
        data = path.read_bytes()
        total += len(data)
        if len(data) > MAX_FILE_BYTES or len(data) != record.get("size") or sha256(data) != record.get("sha256"):
            raise AcquisitionError(f"Hash/size verification failed: {rel}")
    if total > MAX_TOTAL_BYTES: raise AcquisitionError("Bundle exceeds total size limit.")
    all_entries = list(skill_root.rglob("*"))
    if any(p.is_symlink() for p in all_entries):
        raise AcquisitionError("Bundle contains a symbolic link.")
    actual = {p.relative_to(skill_root).as_posix() for p in all_entries if p.is_file()}
    if actual != expected: raise AcquisitionError("Bundle contains unmanifested or missing files.")
    fields = parse_skill_md((skill_root / "SKILL.md").read_text(encoding="utf-8"))
    if fields["name"] != manifest.get("skill_name"): raise AcquisitionError("Manifest and SKILL.md skill names do not match.")
    return bundle, manifest, fields

def install_skill(args):
    bundle, manifest, fields = verify_bundle(args.bundle)
    if not args.license_reviewed or not args.security_reviewed or not args.apply:
        raise AcquisitionError("Install requires all three explicit flags: --license-reviewed --security-reviewed --apply.")
    if not fields.get("license") and manifest.get("license_evidence") == "unknown":
        raise AcquisitionError("No license evidence found. Do not install until license is established upstream.")
    if args.scope == "project":
        base, rel = Path(args.workspace).expanduser().resolve(), PROJECT_AGENTS[args.agent]
        if not base.is_dir(): raise AcquisitionError("Project workspace must already exist and be a directory.")
    else:
        base, rel = Path(args.home).expanduser().resolve(), USER_AGENTS[args.agent]
        if not base.is_dir(): raise AcquisitionError("Home directory must already exist and be a directory.")
    destination = base / rel / manifest["skill_name"]
    if destination.exists() or destination.is_symlink():
        raise AcquisitionError(f"Skill already exists at {destination}; no overwrite is supported.")
    # Refuse pre-existing symlinked adapter directories so an install cannot be
    # redirected outside the selected workspace/home by a linked parent path.
    cursor = base
    for part in PurePosixPath(rel).parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise AcquisitionError(f"Agent adapter path contains a symbolic link: {cursor}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    cursor = base
    for part in PurePosixPath(rel).parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise AcquisitionError(f"Agent adapter path contains a symbolic link: {cursor}")
    staging = Path(tempfile.mkdtemp(prefix=".skill-install-", dir=str(destination.parent)))
    try:
        staged_skill = staging / manifest["skill_name"]
        staged_skill.mkdir()
        for record in manifest["files"]:
            relpath = PurePosixPath(record["path"])
            source, target = bundle / "skill" / Path(*relpath.parts), staged_skill / Path(*relpath.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            target.chmod(0o644)
        os.replace(staged_skill, destination)
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    print(json.dumps({"status":"installed","agent":args.agent,"scope":args.scope,"path":str(destination),"skill_name":manifest["skill_name"],"executed_scripts":False,"overwritten":False}, indent=2))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    fetch = sub.add_parser("fetch", help="Fetch a GitHub skill into an untrusted review bundle.")
    fetch.add_argument("--source", required=True)
    fetch.add_argument("--ref")
    fetch.add_argument("--skill-path")
    fetch.add_argument("--dest", required=True)
    fetch.set_defaults(func=fetch_skill)
    install = sub.add_parser("install", help="Install a reviewed bundle into an agent skill directory.")
    install.add_argument("--bundle", required=True)
    install.add_argument("--agent", choices=sorted(PROJECT_AGENTS), required=True)
    install.add_argument("--scope", choices=("project", "user"), default="project")
    install.add_argument("--workspace", default=".")
    install.add_argument("--home", default=str(Path.home()))
    install.add_argument("--license-reviewed", action="store_true")
    install.add_argument("--security-reviewed", action="store_true")
    install.add_argument("--apply", action="store_true")
    install.set_defaults(func=install_skill)
    args = parser.parse_args()
    try: args.func(args)
    except (AcquisitionError, OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
