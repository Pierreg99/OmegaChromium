"""Platform capability inventory; never implies native build acceptance."""
from dataclasses import dataclass
import platform
from importlib.metadata import PackageNotFoundError, version

@dataclass(frozen=True)
class Target:
    engine: str
    state: str

TARGETS = {
    'Windows': Target('Qt WebEngine / Chromium', 'source'),
    'Linux': Target('Qt WebEngine / Chromium', 'source'),
    'Darwin': Target('Qt WebEngine / Chromium', 'source'),
    'Android': Target('System WebView / Chromium', 'source'),
    'iOS': Target('WebKit / research', 'planned'),
    'iPadOS': Target('WebKit / research', 'planned'),
}

def inventory(system=None, machine=None, lookup=version):
    system = platform.system() if system is None else system
    machine = platform.machine() if machine is None else machine
    target = TARGETS.get(system, Target('unknown', 'unsupported'))
    packages = {}
    for name in ('PySide6', 'PySide6-Essentials', 'PySide6-Addons', 'shiboken6'):
        try:
            packages[name] = lookup(name)
        except PackageNotFoundError:
            packages[name] = None
    return {'system': system, 'machine': machine, 'engine': target.engine,
            'source_state': target.state, 'packages': packages,
            'native_acceptance': 'NOT_RUN'}

if __name__ == '__main__':
    import json
    print(json.dumps(inventory(), indent=2))
