"""Publish the release ZIP and its HMW FastDL files."""

import shutil
import sys
from pathlib import Path
from zipfile import ZipFile


archive = Path(sys.argv[1])
site = Path(sys.argv[2])
map_name = "mp_nuketown_xmas"
files = {f"{map_name}.ff", f"{map_name}_load.ff", f"{map_name}.arena"}
destination = site / "fastdl" / "hmw-usermaps" / map_name

with ZipFile(archive) as release:
    members = [member for member in release.infolist() if not member.is_dir()]
    expected = {f"{map_name}/{name}" for name in files}
    if len(members) != len(expected) or {member.filename for member in members} != expected:
        raise ValueError("The release ZIP must contain the three files in mp_nuketown_xmas/.")

    destination.mkdir(parents=True, exist_ok=True)
    for member in members:
        with release.open(member) as source, (destination / Path(member.filename).name).open("wb") as output:
            shutil.copyfileobj(source, output)

shutil.copyfile(archive, site / "maps" / "nuketown.zip")
