This readme file was generated on  2026-12-09  by  Nigel K. Phillips 

# GENERAL INFORMATION

- **Project name:** 6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark

- **Version:** v1.0.0

- **Short description:** Deterministic physical-layer simulation tool built with NVIDIA Sionna for evaluating 5G/6G LDPC transport-block segmentation and handshake failure probability of Post-Quantum Cryptography versus classical Elliptic Curve Cryptography.

___

# PROJECT OVERVIEW

- **Full description:** Reproducible link-level physical-layer benchmark built with NVIDIA Sionna (v0.19.1), TensorFlow (2.15.1), and tf-keras (2.15.0) that quantifies transport-block segmentation overhead and handshake failure probability for Post-Quantum Cryptography (ML-KEM-768 + ML-DSA-65, 3,840 bytes / 30 transport blocks) compared to classical Elliptic Curve Cryptography (ECC, 256 bytes / 2 transport blocks) across Eb/N0 regimes (1.0 dB to 5.0 dB) over noisy 5G/6G LDPC-coded AWGN channels (Seed=42, 16-QAM, rate-1/2 5G NR LDPC).

- **Date of creation:** 2026-12-07 - 2026-12-09

- **Project Organization:**
- sionna_pqc_channel_sim.py — Standalone deterministic simulation source code computing single-block BLER and multi-block handshake failure rates across Eb/N0 (1.0 dB to 5.0 dB) and exporting bler_comparison.png.
- requirements.txt — Pinned Python package dependencies (sionna==0.19.1, tensorflow==2.15.1, tf-keras==2.15.0, numpy==1.26.4, matplotlib==3.8.4).
- bler_comparison.png — Static output resource (300 DPI semi-log waterfall plot comparing single-block BLER, classical ECC handshake failure, and PQC handshake failure).
- README.md — Project documentation, installation guide, usage instructions, and verification benchmarks.

- **Software project size:** ~220 KB (core repository files uncompressed, excluding local .venv virtual environment)

___

# INSTALLATION

- **Step by step instructions:**
1. Clone the repository and enter the project directory:

       git clone https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark.git
       cd sionna-6g-pqc-transport-benchmark

2. Create and activate an isolated Python 3.11 (or 3.10) virtual environment:

       python3.11 -m venv .venv
       source .venv/bin/activate

3. Upgrade pip and install the pinned dependencies:

       pip install --upgrade pip
       pip install -r requirements.txt

- **System requirements:**
- Operating Systems: Tested on macOS (arm64 / Apple Silicon, CPU execution); compatible with Linux (x86_64 and arm64) and Windows WSL2.
- Python Runtime: Python 3.10 or 3.11 (Python 3.11 used for verification).
- Hardware: Standard multi-core CPU (no GPU required).

- **Required libraries, packages, modules:**
- sionna==0.19.1
- tensorflow==2.15.1
- tf-keras==2.15.0
- numpy==1.26.4
- matplotlib==3.8.4

- **Setup requirements:**
- PYTHONHASHSEED=42 and TF_USE_LEGACY_KERAS=1 (both set automatically inside sionna_pqc_channel_sim.py prior to importing TensorFlow and Sionna).

- **Known issues:**
- **macOS Conda / Anaconda `libLLVM.dylib` (`Dr.Jit` / `Mitsuba`):** Importing `sionna` initializes `sionna.rt` (`mitsuba`/`drjit`), which requires `libLLVM.dylib`. `sionna_pqc_channel_sim.py` now auto-detects `libLLVM.dylib` on macOS; if running inside a minimal Conda environment without Xcode Command Line Tools (`xcode-select --install`), install `llvmdev` (`conda install -c conda-forge llvmdev`) or set `export DRJIT_LIBLLVM_PATH=$CONDA_PREFIX/lib/libLLVM.dylib`.
- Running on Python 3.12+ or with numpy>=2.0 causes dependency/wheel incompatibility with tensorflow==2.15.1 and sionna==0.19.1.
- Installing tensorflow==2.15.1 without tf-keras==2.15.0 raises ModuleNotFoundError: No module named 'tensorflow.keras' on modern platforms (including Apple Silicon arm64). Always install via requirements.txt inside a dedicated virtual environment.

___

# USAGE

- **Step by step instructions:**
1. With the .venv environment activated, execute the benchmark script:

       python sionna_pqc_channel_sim.py

2. Expected output and behavior:
   - Prints a deterministic sweep (Seed=42, 16-QAM, rate-1/2 5G NR LDPC, k=1024 info bits / 128 bytes per block, n=2048 coded bits, 20 decoder iterations, batch_size=2000) across Eb/N0 from 1.0 dB to 5.0 dB (~34.6s runtime on Apple Silicon CPU):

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

   - Generates bler_comparison.png in the repository root plotting single-block BLER, classical ECC handshake failure probability, and PQC handshake failure probability.

- **Known limitations:**
- Models an AWGN physical channel without multipath fading, HARQ incremental redundancy, or upper-layer TCP/QUIC packetization dynamics.
- Single-block BLER values of 0.00000 at high SNR (4.5 dB and 5.0 dB over 2,000 blocks) are floored at 1e-6 for logarithmic visualization.
- Minor Monte Carlo RNG variance (~12.8x–13.7x handshake failure overhead at 4.0 dB Eb/N0 across 2,000 blocks/point) occurs between arm64 (Apple Silicon + tf-keras==2.15.0) and x86_64 TensorFlow CPU builds, while preserving the ~13x physical-layer transport penalty.

___

# LICENSE

- **Software License:** MIT License (see repository license metadata and header declarations).

- **Preferred citation:**

    @software{phillips2026sionna6gpqc,
      author       = {Phillips, Nigel K.},
      title        = {{6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark: Deterministic NVIDIA Sionna Simulation of ML-KEM-768 and ML-DSA-65 Handshake Segmentation}},
      year         = {2026},
      publisher    = {NYU UltraViolet},
      orcid        = {0009-0000-8520-5926},
      url          = {https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark}
    }

___

# CONTACT INFORMATION

### Contact
- **Name:** Nigel K. Phillips
- **Role:** Principal Investigator, Developer, Maintainer, Copyright Owner
- **ORCID:** 0009-0000-8520-5926
- **Institution:** New York University / QSECDEF / The Johns Hopkins University 
- **Email:** nkp2060@nyu.edu

### Contact
- **Name:** Nigel K. Phillips (Secondary / Archival Contact)
- **Role:** Maintainer
- **ORCID:** 0009-0000-8520-5926
- **Institution:** Purdue University / QSECDEF 
- **Email:** phill775@purdue.edu

___

# ACKNOWLEDGEMENTS

- **Funding:** Developed independently with compute/program resources through the NVIDIA 6G Developer Program (no external grant number).

- **Publications using our software:** Deposited in NYU UltraViolet (Deposit ID: R_9rq29BZvWyVvh43).

- **Project is available:**
- GitHub: https://github.com/swooshcodebackuprepos/sionna-6g-pqc-transport-benchmark
- Institutional Repository: NYU UltraViolet (https://ultraviolet.library.nyu.edu)
- **Related relationships:**
- Related NYU UltraViolet Software Deposit: Quantum Portfolio Optimization – Binary Quadratic Model Implementation on D-Wave Leap Hybrid Sampler (DOI: 10.58153/1jp34-1m732).
- Ancillary research framework: QSECDEF post-quantum transport and DNS/DNSSEC fragmentation benchmarks.
- **Contributors:**
- Nigel K. Phillips — Conceptualization, simulation design, implementation, verification, and documentation.
