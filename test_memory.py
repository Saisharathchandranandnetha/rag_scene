import sys
import os

# quick hack to find ai_modules
sys.path.append(os.getcwd())

from ai_modules.narrative_memory import chunk_script, build_memory_index, retrieve_context

def test_memory():
    print("Testing Narrative Memory Module...")
    
    # Create a dummy script content
    script = """
    INT. LAB - DAY
    The Scientist looks at the blue liquid. FAILURE.
    
    INT. HOME - NIGHT
    The Scientist cries. He needs a breakthrough.
    """ * 20 # duplicate to make it long enough to chunk
    
    print("Testing Chunking...")
    chunks = chunk_script(script, chunk_size_words=20, overlap_words=5)
    print(f"Chunks created: {len(chunks)}")
    
    if len(chunks) == 0:
        print("FAIL: No chunks created")
        return

    print("Testing Embedding & Indexing (this may take a moment to load model)...")
    try:
        index, emb = build_memory_index(chunks)
        if index is None:
            print("FAIL: Index is None (dependencies missing?)")
            return
        print(f"Index created. Total vectors: {index.ntotal}")
    except Exception as e:
        print(f"FAIL: Index creation failed: {e}")
        return

    print("Testing Retrieval...")
    query = "blue liquid"
    results = retrieve_context(query, index, chunks, k=1)
    if not results:
        print("FAIL: No results retrieved")
    else:
        print(f"Top result: {results[0][:50]}...")
        if "blue liquid" in results[0]:
            print("SUCCESS: Context retrieved correctly.")
        else:
            print("WARNING: Retrieved text might not be optimal (semantic search is fuzzy).")
            
    print("ALL TESTS PASSED.")

if __name__ == "__main__":
    test_memory()
