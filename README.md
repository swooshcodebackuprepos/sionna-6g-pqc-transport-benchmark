# 6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark (NVIDIA Sionna)

## General Information
- **Title:** 6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark: Deterministic NVIDIA Sionna Simulation of ML-KEM-768 and ML-DSA-65 Handshake Segmentation
- **Author:** Nigel K. Phillips (`ORCID: 0009-0000-8520-5926`)
- **Repository:** https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark
- **License:** MIT License
- **Related UltraViolet Software Deposit:** `DOI: 10.58153/1jp34-1m732`

## Project Overview
Reproducible, deterministic physical-layer simulation built with **NVIDIA Sionna (`0.19.1`)**, **TensorFlow (`2.15.1`)**, and **`tf-keras` (`2.15.0`)** evaluating 5G/6G LDPC transport-block segmentation and handshake failure probability for **Post-Quantum Cryptography (`ML-KEM-768 + ML-DSA-65`, `3,840 bytes` / `30` transport blocks)** versus **Classical Elliptic Curve Cryptography (`ECC`, `256 bytes` / `2` transport blocks)** across $E_b/N_0$ regimes (`1.0 dB` to `5.0 dB`, `Seed=42`, `16-QAM`, rate-`1/2` 5G NR LDPC).

## File & Directory Inventory
- `sionna_pqc_channel_sim.py` — Standalone deterministic simulation script computing single-block BLER and multi-block handshake failure rates across $E_b/N_0$ (`1.0 dB` to `5.0 dB`) and exporting `bler_comparison.png`.
- `requirements.txt` — Pinned Python dependencies (`sionna==0.19.1`, `tensorflow==2.15.1`, `tf-keras==2.15.0`, `numpy==1.26.4`, `matplotlib==3.8.4`).
- `bler_comparison.png` — Generated semi-log comparison plot (`300 DPI`) of handshake failure / retransmission probability versus $E_b/N_0$.
- `README.md` — Software documentation, environment specifications, and reproduction instructions.

## System & Software Requirements
> **Compatibility Requirement:** `tensorflow==2.15.1` and `sionna==0.19.1` require **Python `3.10` or `3.11`**, **`tf-keras==2.15.0`**, and **`numpy < 2.0`** (`numpy==1.26.4`). Running on Python `3.12+` or without `tf-keras==2.15.0` raises `ModuleNotFoundError: No module named 'tensorflow.keras'`.

- **Tested Environment:** macOS (`arm64` / Apple Silicon), `Python 3.11`, CPU execution (`34.61s` runtime). Also compatible with Linux (`x86_64` / `arm64`) and Windows WSL2 under Python `3.10`–`3.11`.
- **Hardware:** Standard multi-core CPU (no GPU required).

## Installation & Reproduction Instructions
```bash
git clone https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark.git
cd sionna-6g-pqc-transport-benchmark

python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python sionna_pqc_channel_sim.py
```
## Simulation Parameters & Verified Reference Output (Seed=42)
- **Modulation & Coding:** 16-QAM (4 bits/symbol), 5G NR LDPC (code_rate = 0.5, k = 1024 info bits / 128 bytes per block, n = 2048 coded bits, 20 decoder iterations), AWGN channel, batch_size = 2000.
- **Verified Stdout (Python 3.11, sionna==0.19.1, tensorflow==2.15.1, tf-keras==2.15.0):**

| Eb/N0 (dB) | Single-Block BLER (128 B) | Classical ECC Fail (2 blks) | PQC Handshake Fail (30 blks) |
| :---: | :---: | :---: | :---: |
| 1.0 | 1.00000 | 1.00000 | 1.00000 |
| 1.5 | 1.00000 | 1.00000 | 1.00000 |
| 2.0 | 1.00000 | 1.00000 | 1.00000 |
| 2.5 | 0.99650 | 0.99999 | 1.00000 |
| 3.0 | 0.82000 | 0.96760 | 1.00000 |
| 3.5 | 0.21900 | 0.39004 | 0.99940 |
| 4.0 | 0.01150 | 0.02287 | 0.29319 |
| 4.5 | 0.00000 (1e-6 plot floor) | 0.00000 | 0.00003 |
| 5.0 | 0.00000 (1e-6 plot floor) | 0.00000 | 0.00003 |

- **Plot Output:** Writes bler_comparison.png to the repository root (using a 1e-6 floor on the logarithmic axis when zero block errors occur in a batch).

## Citation

    @software{phillips2026sionna6gpqc,
      author       = {Phillips, Nigel K.},
      title        = {{6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark: Deterministic NVIDIA Sionna Simulation of ML-KEM-768 and ML-DSA-65 Handshake Segmentation}},
      year         = {2026},
      publisher    = {NYU UltraViolet},
      orcid        = {0009-0000-8520-5926},
      url          = {(https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark)}
    }
 note = (
    "- **Cross-Architecture Reproducibility Note:** Minor Monte Carlo RNG variance "
    "(~12.8x–13.7x handshake failure overhead at 4.0 dB Eb/N0 across 2,000 blocks/point) "
    "occurs between `arm64` (Apple Silicon + `tf-keras==2.15.0`) and `x86_64` TensorFlow CPU builds, "
    "while preserving the ~13x physical-layer transport penalty.\n\n## Citation"
)
