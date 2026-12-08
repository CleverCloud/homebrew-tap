#!/usr/bin/env python3
"""Aligne Formula/etiage.rb sur la dernière release GitHub de CleverCloud/etiage.

Sort 0 dans les deux cas utiles : formule réécrite, ou déjà identique.
La publication du binaire reste dans le dépôt etiage (étiquette v*).
"""

import hashlib
import io
import json
import tarfile
import urllib.error
import urllib.request
from pathlib import Path

DEPOT = "CleverCloud/etiage"
AGENT = "clevercloud-homebrew-tap"
RACINE = Path(__file__).resolve().parent.parent
FORMULE = RACINE / "Formula" / "etiage.rb"


def lire_json(url: str) -> dict:
    requete = urllib.request.Request(
        url,
        headers={"User-Agent": AGENT, "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(requete, timeout=60) as reponse:
        return json.load(reponse)


def telecharger(url: str) -> bytes:
    requete = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(requete, timeout=120) as reponse:
        return reponse.read()


def formule(version: str, sha: str) -> str:
    # Regenerated in full. A formula diff is a version or archive change,
    # never a hand edit to keep.
    return f"""class Etiage < Formula
  desc "Watch disk space on a macOS workstation and never delete"
  homepage "https://github.com/{DEPOT}"
  url "https://github.com/{DEPOT}/releases/download/v{version}/etiage-{version}_macos.tar.gz"
  sha256 "{sha}"
  license "Apache-2.0"

  depends_on arch: :arm64
  depends_on :macos

  def install
    bin.install "etiage"
  end

  def caveats
    <<~EOS
      etiage measures and warns. It never deletes, and it does not start by itself.
      Run `etiage installer` once to write the LaunchAgent and print the two
      blocks to paste by hand. The installer does not edit harness configuration.
    EOS
  end

  test do
    assert_match version.to_s, shell_output("#{{bin}}/etiage --version")
  end
end
"""


def archive_contient_le_binaire(donnees: bytes) -> None:
    with tarfile.open(fileobj=io.BytesIO(donnees), mode="r:gz") as archive:
        noms = archive.getnames()
    if "etiage" not in noms:
        raise SystemExit(f"archive has no top-level etiage binary: {noms}")


def main() -> None:
    release = lire_json(f"https://api.github.com/repos/{DEPOT}/releases/latest")
    etiquette = release.get("tag_name") or ""
    if not etiquette.startswith("v"):
        raise SystemExit(f"unexpected tag: {etiquette!r}")
    version = etiquette[1:]
    nom = f"etiage-{version}_macos.tar.gz"
    noms = [asset.get("name") for asset in release.get("assets") or []]
    if nom not in noms:
        raise SystemExit(f"{nom} missing from {etiquette} ({noms})")
    url = f"https://github.com/{DEPOT}/releases/download/{etiquette}/{nom}"
    donnees = telecharger(url)
    archive_contient_le_binaire(donnees)
    sha = hashlib.sha256(donnees).hexdigest()
    texte = formule(version, sha)
    if FORMULE.is_file() and FORMULE.read_text() == texte:
        print(f"unchanged {version}")
        return
    FORMULE.parent.mkdir(parents=True, exist_ok=True)
    FORMULE.write_text(texte)
    print(f"updated {version}")


if __name__ == "__main__":
    try:
        main()
    except urllib.error.URLError as erreur:
        raise SystemExit(f"network: {erreur}") from erreur
