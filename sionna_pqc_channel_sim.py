import os
import sys
import glob

# Auto-detect libLLVM.dylib on macOS (fixes Dr.Jit/Mitsuba import in Anaconda/Conda envs)
if sys.platform == "darwin" and "DRJIT_LIBLLVM_PATH" not in os.environ:
    candidate_patterns = [
        "/Library/Developer/CommandLineTools/usr/lib/libLLVM.dylib",
        "/Applications/Xcode.app/Contents/Developer/usr/lib/libLLVM.dylib",
        os.path.join(sys.prefix, "lib", "libLLVM*.dylib"),
        "/opt/homebrew/opt/llvm/lib/libLLVM.dylib",
        "/usr/local/opt/llvm/lib/libLLVM.dylib",
    ]
    for pattern in candidate_patterns:
        matches = glob.glob(pattern)
        if matches:
            os.environ["DRJIT_LIBLLVM_PATH"] = matches[0]
            break

import os
import time
import numpy as np

# Enforce deterministic execution before importing TensorFlow / Sionna
SEED = 42
os.environ["PYTHONHASHSEED"] = str(SEED)
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
# Helps avoid Keras 3 incompatibility if tf-keras is installed alongside TF 2.15
os.environ.setdefault("TF_USE_LEGACY_KERAS", "1")

np.random.seed(SEED)

import tensorflow as tf
tf.random.set_seed(SEED)

import matplotlib.pyplot as plt
import sionna
from sionna.mapping import Constellation, Mapper, Demapper
from sionna.fec.ldpc.encoding import LDPC5GEncoder
from sionna.fec.ldpc.decoding import LDPC5GDecoder
from sionna.channel import AWGN
from sionna.utils import ebnodb2no


def run_benchmark(output_path: str = "bler_comparison.png") -> None:
    start_time = time.time()

    # Re-seed TF at start of run so repeated invocations in one process are deterministic
    np.random.seed(SEED)
    tf.random.set_seed(SEED)

    # Link-level parameters (5G/6G 16-QAM, rate-1/2 LDPC)
    num_bits_per_symbol = 4  # 16-QAM
    code_rate = 0.5
    k = 1024                 # Information bits per LDPC transport block (128 bytes)
    n = int(k / code_rate)   # Coded bits per block (2048 bits)

    # Handshake payload sizes in transport blocks:
    # Classical TLS 1.3 / ECC (~256 bytes = 2,048 bits) -> 2 blocks
    # PQC ML-KEM-768 + ML-DSA-65 (~3,840 bytes = 30,720 bits) -> 30 blocks
    ecc_blocks = 2
    pqc_blocks = 30

    ebno_dbs = np.linspace(1.0, 5.0, 9)
    batch_size = 2000

    constellation = Constellation("qam", num_bits_per_symbol=num_bits_per_symbol)
    mapper = Mapper(constellation=constellation)
    demapper = Demapper("app", constellation=constellation)
    encoder = LDPC5GEncoder(k, n)
    decoder = LDPC5GDecoder(encoder, hard_out=True, num_iter=20)
    channel = AWGN()

    block_error_rates = []
    ecc_handshake_fail_rates = []
    pqc_handshake_fail_rates = []

    print(f"Running NVIDIA Sionna v{sionna.__version__} PQC vs. ECC 6G Link Benchmark (Seed={SEED})...")
    for ebno_db in ebno_dbs:
        no = ebnodb2no(float(ebno_db), num_bits_per_symbol=num_bits_per_symbol, coderate=code_rate)
        bits = tf.cast(tf.random.uniform([batch_size, k], 0, 2, dtype=tf.int32), tf.float32)
        c = encoder(bits)
        x = mapper(c)
        y = channel([x, no])
        llr = demapper([y, no])
        b_hat = decoder(llr)

        # Single-block error rate (BLER)
        bit_errors = tf.reduce_sum(tf.abs(bits - b_hat), axis=-1)
        bler = float(tf.reduce_mean(tf.cast(bit_errors > 0, tf.float32)).numpy())
        bler = max(bler, 1e-6)  # Floor for clean log plotting

        # Full handshake failure probability across segmented transport blocks: 1 - (1 - BLER)^N
        ecc_fail = 1.0 - (1.0 - bler) ** ecc_blocks
        pqc_fail = 1.0 - (1.0 - bler) ** pqc_blocks

        block_error_rates.append(bler)
        ecc_handshake_fail_rates.append(ecc_fail)
        pqc_handshake_fail_rates.append(pqc_fail)

        print(
            f"Eb/N0 = {ebno_db:4.1f} dB | Single-Block BLER = {bler:.5f} | "
            f"ECC Handshake Fail (2 blks) = {ecc_fail:.5f} | PQC Handshake Fail (30 blks) = {pqc_fail:.5f}"
        )

    elapsed = time.time() - start_time
    print(f"\nBenchmark completed deterministically in {elapsed:.2f}s.")

    # Save reproducible figure
    plt.figure(figsize=(8, 5))
    plt.semilogy(ebno_dbs, block_error_rates, "o--", label="Single 5G/6G LDPC Block (128 B)")
    plt.semilogy(ebno_dbs, ecc_handshake_fail_rates, "s-", label="Classical ECC Handshake (256 B / 2 blocks)")
    plt.semilogy(
        ebno_dbs,
        pqc_handshake_fail_rates,
        "^-",
        linewidth=2,
        label="PQC ML-KEM-768 + ML-DSA-65 (3,840 B / 30 blocks)",
    )
    plt.title("6G Link-Level Handshake Failure Rate: Classical ECC vs. Post-Quantum Cryptography")
    plt.xlabel("Eb/N0 (dB)")
    plt.ylabel("Handshake Failure / Retransmission Probability")
    plt.grid(True, which="both", linestyle=":", alpha=0.7)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Saved {output_path}")


if __name__ == "__main__":
    run_benchmark()
