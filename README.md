# 6G Link-Level Post-Quantum Cryptography (PQC) Transport Benchmark (NVIDIA Sionna)

Reproducible link-level physical-layer benchmark built with **NVIDIA Sionna** evaluating transport-block segmentation and handshake failure probability for **Post-Quantum Cryptography (ML-KEM-768 + ML-DSA-65)** vs. **Classical ECC** over noisy 5G/6G LDPC-coded channels.

## Reproducibility
- **Deterministic Seed:** `42` (`PYTHONHASHSEED`, `numpy`, `tensorflow`)
- **Run Command:**
  ```bash
  pip install -r requirements.txt
  python sionna_pqc_channel_sim.py
