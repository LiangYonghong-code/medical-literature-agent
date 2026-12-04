"""Download the embedding model once, or verify its existing local cache.

This script does not read an API key or call the answer-generation API.
"""

import argparse

from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-small-en-v1.5"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true",
                        help="Only use existing local model files; do not download.")
    args = parser.parse_args()
    model = SentenceTransformer(MODEL_NAME, local_files_only=args.offline)
    vectors = model.encode(["Paracetamol literature retrieval."])
    print(f"Model ready: {MODEL_NAME}; embedding shape: {vectors.shape}")


if __name__ == "__main__":
    main()
