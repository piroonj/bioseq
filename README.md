# Bioseq

Command-line helpers for quick DNA sequence inspection: GC content, base counts, transcription/translation, CpG scans, and simple restriction site searches.

## Installation

```bash
# From the project root
python -m pip install .
# or for isolated use
pipx install .
```

Python 3.9+ is required.

## Usage

Once installed, the `bioseq` entry point is available:

```bash
bioseq <command> [options]
```

Common flags:

- `-s/--seq TEXT` – input DNA sequence (A/C/G/T only)
- `-r/--revcomp` – process the reverse-complement before running the command (where supported)
- `-e/--enz NAME` – restriction enzyme name (for `enzTargetsScan`)

### Commands

| Command | Description | Example |
| --- | --- | --- |
| `gcContent` | Fraction of G/C bases | `bioseq gcContent -s ATGC` |
| `countBases` | Per-base counts | `bioseq countBases -s ATGCAT` |
| `enzTargetsScan` | Find restriction sites (EcoRI, BamHI, HindIII, AccB2I, AasI, AceI) | `bioseq enzTargetsScan -s GAATTCGA -e EcoRI` |
| `transcription` | DNA → RNA | `bioseq transcription -s ATGCGT` |
| `translation` | DNA → protein (simple 3-base codons) | `bioseq translation -s ATGGGCCGTAGA` |
| `cpgScan` | Locate CpG dinucleotides | `bioseq cpgScan -s ATCGCG` |

Add `-h/--help` after any command to see its specific usage.

## Developer Notes

- Source lives in `src/bioseq`.
- Run the unit test suite with `pytest` once the dependency is installed.
- Optional dev extras: `python -m pip install -e .[dev]`.

## Project Metadata

- License: MIT (`LICENSE`)
- Package metadata: `pyproject.toml`
