<p align="center"><img src="doc/source/_static/pyadi-bench-logo.svg" width="500" alt="PyADI-Bench logo"></p>

# pyadi-bench

Python interfaces for controlling lab bench instruments (signal generators, spectrum and network analyzers, power supplies, and more) with a consistent API.

Documentation: https://analogdevicesinc.github.io/pyadi-bench/

## Installation

```bash
pip install pyadi-bench
# optional extras
pip install "pyadi-bench[cli]"   # command line tools
pip install "pyadi-bench[web]"   # web backend
```

## Usage

```python
from adibench.keysight import E36233A

psu = E36233A(address="TCPIP::192.168.1.10::INSTR")
```

Instruments can also be defined in a `bench.yaml` configuration file; see the documentation for details.

## Command line tools

- `pyadi-bench` - query VISA based instruments
- `pyadi-benchiio` - interface with libiio devices

## pytest plugin

Installing the package registers a `pyadi-bench` pytest plugin that provides instrument fixtures from a `bench.yaml` file. See `pytest --help` for options.

## Web backend development

```bash
fastapi dev adibench/web/app.py
```
