"""Offline community addon/package checks. Never connects to a game or server."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--lua-libs", type=Path)
options = parser.parse_args()
if options.lua_libs:
    sys.path.insert(0, str(options.lua_libs.resolve(strict=True)))
from lupa.lua51 import LuaRuntime


def run_lua(path, addon):
    lua = LuaRuntime()
    assert lua.eval("_VERSION") == "Lua 5.1"
    lua.globals().arg = lua.table_from({0: path.as_posix(), 1: addon.as_posix()})
    lua.execute(path.read_text(encoding="utf-8"), name=path.as_posix())


run_lua(ROOT / "tools/coa-addon-tests/test_core.lua", ROOT / "GMCommandCenter_CoA")
run_lua(ROOT / "tools/coa-gathering-tests/cases.lua", ROOT / "CoAGatheringAlerts")
run_lua(ROOT / "tools/coa-release/test_resource.lua", ROOT / "COAResourceMonitor")
gear = ROOT / "CoAGearAdvisor"
run_lua(gear / "tests/scoring.lua", gear / "Scoring.lua")
run_lua(gear / "tests/integration.lua", gear)
spec = importlib.util.spec_from_file_location("lfg_tests", ROOT / "tools/coa-release/test_lfg.py")
lfg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lfg)
result = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(lfg))
if not result.wasSuccessful():
    raise SystemExit(1)
spec = importlib.util.spec_from_file_location("coa_package", ROOT / "tools/coa-release/package.py")
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)
with tempfile.TemporaryDirectory(prefix="coa-package-test-") as directory:
    first, second = Path(directory) / "one", Path(directory) / "two"
    manifest = package.build(first)
    assert package.build(second) == manifest
    assert {p.name: p.read_bytes() for p in first.iterdir()} == {p.name: p.read_bytes() for p in second.iterdir()}
    alternate = Path(directory) / "crlf-source"
    alternate.mkdir()
    shutil.copyfile(ROOT / "coa-addons.json", alternate / "coa-addons.json")
    for entry in manifest["packages"]:
        (alternate / entry["id"]).mkdir()
        for name in entry["files"]:
            text = (ROOT / entry["id"] / name).read_text(encoding="utf-8")
            (alternate / entry["id"] / name).write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
    package.ROOT = alternate
    assert package.build(Path(directory) / "crlf-release") == manifest
    assert manifest["release_id"] == "g1-20261029-r2"
    assert len(manifest["packages"]) == 4
    for entry in manifest["packages"]:
        with zipfile.ZipFile(first / entry["archive"]) as archive:
            assert set(archive.namelist()) == {entry["id"] + "/" + name for name in entry["files"]}
            for name, expected in entry["files"].items():
                assert package.digest(archive.read(entry["id"] + "/" + name)) == expected
    try:
        package.build(first)
    except ValueError:
        pass
    else:
        raise AssertionError("Existing release output was overwritten")
    package.ROOT = ROOT
    monitor_manifest = ROOT / "coa-resource-monitor.json"
    monitor_dir = Path(directory) / "monitor"
    monitor = package.build(monitor_dir, monitor_manifest)
    assert monitor["release_id"] == "resource-monitor-1.0.1"
    assert len(monitor["packages"]) == 1
    entry = monitor["packages"][0]
    assert entry["id"] == "COAResourceMonitor" and entry["version"] == "1.0.1"
    assert entry["requires_server"] is None
    assert entry == next(p for p in manifest["packages"] if p["id"] == entry["id"])
    assert (monitor_dir / entry["archive"]).read_bytes() == (first / entry["archive"]).read_bytes()
    gear_manifest = ROOT / "coa-gear-advisor.json"
    gear_first, gear_second = Path(directory) / "gear-one", Path(directory) / "gear-two"
    release = package.build(gear_first, gear_manifest)
    assert package.build(gear_second, gear_manifest) == release
    assert {p.name: p.read_bytes() for p in gear_first.iterdir()} == {
        p.name: p.read_bytes() for p in gear_second.iterdir()}
    assert release["release_id"] == "gear-advisor-1.0.1"
    assert len(release["packages"]) == 1
    entry = release["packages"][0]
    assert entry["id"] == "CoAGearAdvisor" and entry["version"] == "1.0.1"
    metadata = json.loads((gear / "manifest.json").read_text(encoding="utf-8"))
    assert metadata["version"] == entry["version"]
    with zipfile.ZipFile(gear_first / entry["archive"]) as archive:
        assert set(archive.namelist()) == {"CoAGearAdvisor/" + name for name in entry["files"]}
        assert package.digest((gear_first / entry["archive"]).read_bytes()) == entry["sha256"]
        for name, expected in entry["files"].items():
            assert package.digest(archive.read("CoAGearAdvisor/" + name)) == expected
        for name, expected in metadata["files"].items():
            assert entry["files"][name] == expected
        for name, expected in metadata["tests"].items():
            assert entry["files"][name] == expected["sha256"]
    alternate_gear = alternate / "CoAGearAdvisor"
    alternate_gear.mkdir()
    shutil.copyfile(gear_manifest, alternate / "coa-gear-advisor.json")
    for name in entry["files"]:
        target = alternate_gear / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((gear / name).read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8"))
    package.ROOT = alternate
    assert package.build(Path(directory) / "gear-crlf", alternate / "coa-gear-advisor.json") == release
    try:
        package.build(gear_first, alternate / "coa-gear-advisor.json")
    except ValueError:
        pass
    else:
        raise AssertionError("Existing Gear Advisor release output was overwritten")
print("PACKAGE TESTS PASSED: four G1 packages, standalone Resource Monitor and Gear Advisor; deterministic LF/CRLF source builds, exact per-file/archive hashes, TOC coverage, no overwrite")
print("Offline scope only. LFG accepted-DBC validation is skipped without the external game data; real rendering, sound and server acceptance are separate.")
