#!/usr/bin/env python3
"""
NEXUS Plugins Catalog Builder (Incremental & Multi-Version)
Scans all compiled plugin ZIPs, maintains version history, avoids re-processing unchanged files,
and generates catalog.json with SemVer sorting.
"""

import os
import zipfile
import json
import hashlib
import base64
from packaging.version import parse as parse_version


def get_file_hash(filepath: str) -> str:
    hasher = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            hasher.update(chunk)
    return hasher.hexdigest()


def semver_key(v_str: str):
    try:
        return parse_version(v_str)
    except Exception:
        parts = []
        for p in v_str.split('.'):
            try:
                parts.append(int(p))
            except ValueError:
                parts.append(0)
        return parts


def build_catalog(repo_dir: str, repo_slug: str = "sr00t3d/nexus-plugins"):
    cache_path = os.path.join(repo_dir, "catalog_cache.json")
    catalog_path = os.path.join(repo_dir, "catalog.json")

    cache = {}
    if os.path.exists(cache_path):
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cache = json.load(f)
        except Exception:
            cache = {}

    zip_files = [f for f in sorted(os.listdir(repo_dir)) if f.endswith('.zip')]
    processed_files = {}

    for zfile in zip_files:
        zpath = os.path.join(repo_dir, zfile)
        fhash = get_file_hash(zpath)

        # Check cache
        if zfile in cache and cache[zfile].get("hash") == fhash:
            print(f"[CACHE] Using cached metadata for {zfile}")
            processed_files[zfile] = cache[zfile]["meta"]
            continue

        print(f"[PROCESS] Reading ZIP archive {zfile}...")
        meta = {
            "file": zfile,
            "hash": fhash,
            "slug": zfile.replace('.zip', '').split('-')[0],
            "name": zfile.replace('.zip', '').replace('-', ' ').title(),
            "version": "1.0.0",
            "description": "",
            "author": "NEXUS Core",
            "author_url": "",
            "website": "",
            "category": "Utilitários",
            "zip_url": f"https://raw.githubusercontent.com/{repo_slug}/main/{zfile}",
            "icon": None
        }

        try:
            with zipfile.ZipFile(zpath, 'r') as z:
                for entry in z.namelist():
                    base_entry = os.path.basename(entry)
                    if base_entry == "plugin.json":
                        try:
                            pdata = json.loads(z.read(entry).decode('utf-8'))
                            if isinstance(pdata, dict):
                                meta.update(pdata)
                                meta["zip_url"] = f"https://raw.githubusercontent.com/{repo_slug}/main/{zfile}"
                        except Exception as e:
                            print(f"  Warning: failed to parse plugin.json in {zfile}: {e}")
                    elif base_entry == "icon.svg" and not meta.get("icon"):
                        svg_bytes = z.read(entry)
                        meta["icon"] = "data:image/svg+xml;base64," + base64.b64encode(svg_bytes).decode('utf-8')
        except Exception as e:
            print(f"  Error reading {zfile}: {e}")

        # Ensure slug is sanitized
        if meta.get("slug"):
            meta["slug"] = meta["slug"].lower().strip()

        processed_files[zfile] = meta
        cache[zfile] = {
            "hash": fhash,
            "meta": meta
        }

    # Clean cache of deleted zip files
    cache = {k: v for k, v in cache.items() if os.path.exists(os.path.join(repo_dir, k))}

    # Group all releases by plugin slug
    plugins_by_slug = {}
    for zfile, meta in processed_files.items():
        slug = meta.get("slug")
        if not slug:
            continue

        if slug not in plugins_by_slug:
            plugins_by_slug[slug] = {
                "slug": slug,
                "releases": []
            }
        plugins_by_slug[slug]["releases"].append(meta)

    # Build final catalog
    final_catalog = []
    for slug, pinfo in plugins_by_slug.items():
        releases = pinfo["releases"]
        # Sort releases by SemVer ascending
        releases.sort(key=lambda r: semver_key(r.get("version", "0.0.0")))

        latest = releases[-1]
        all_versions = {}
        for r in releases:
            v = r.get("version", "1.0.0")
            all_versions[v] = r.get("zip_url")

        catalog_entry = {
            "slug": slug,
            "name": latest.get("name", slug.title()),
            "version": latest.get("version", "1.0.0"),
            "description": latest.get("description", ""),
            "author": latest.get("author", "NEXUS"),
            "author_url": latest.get("author_url", ""),
            "website": latest.get("website", ""),
            "category": latest.get("category", "Geral"),
            "zip_url": latest.get("zip_url", ""),
            "icon": latest.get("icon"),
            "versions": all_versions
        }
        final_catalog.append(catalog_entry)

    # Sort catalog by name
    final_catalog.sort(key=lambda p: p.get("name", "").lower())

    with open(catalog_path, 'w', encoding='utf-8') as f:
        json.dump(final_catalog, f, indent=2, ensure_ascii=False)

    with open(cache_path, 'w', encoding='utf-8') as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

    print(f"\n[DONE] Successfully generated catalog.json with {len(final_catalog)} unique plugins ({len(processed_files)} release packages).")


if __name__ == "__main__":
    repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    build_catalog(repo_dir)
