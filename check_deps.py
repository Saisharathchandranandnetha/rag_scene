import sys
print(f"Python: {sys.version}")
try:
    import pypdf
    print(f"✅ pypdf: {pypdf.__version__}")
except ImportError as e:
    print(f"❌ pypdf failed: {e}")

try:
    import faiss
    print(f"✅ faiss: installed")
except ImportError as e:
    print(f"❌ faiss failed: {e}")

try:
    from sentence_transformers import SentenceTransformer
    print(f"✅ sentence-transformers: installed")
except ImportError as e:
    print(f"❌ sentence-transformers failed: {e}")
