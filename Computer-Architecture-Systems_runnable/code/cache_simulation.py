"""
cache_simulation.py

Very simple cache simulation stub to illustrate concepts from the report:
- Direct-mapped cache
- Tag/index/offset calculations
This is not a full simulator, but a teaching tool.
"""

CACHE_LINES = 8  # small cache for demo
BLOCK_SIZE = 4   # bytes per block

def address_to_fields(address: int):
    # For simplicity: index = (address // BLOCK_SIZE) % CACHE_LINES
    block_num = address // BLOCK_SIZE
    index = block_num % CACHE_LINES
    tag = block_num // CACHE_LINES
    offset = address % BLOCK_SIZE
    return tag, index, offset

def simulate_access(trace):
    cache = [{"tag": None, "valid": False} for _ in range(CACHE_LINES)]
    hits = 0
    misses = 0
    for addr in trace:
        tag, index, offset = address_to_fields(addr)
        line = cache[index]
        if line["valid"] and line["tag"] == tag:
            hits += 1
            outcome = "HIT"
        else:
            misses += 1
            cache[index] = {"tag": tag, "valid": True}
            outcome = "MISS"
        print(f"Access {addr:4d} -> tag={tag}, index={index}, offset={offset} : {outcome}")
    print(f"Total accesses: {len(trace)}, Hits: {hits}, Misses: {misses}, Hit rate: {hits/len(trace):.2f}")

if __name__ == "__main__":
    # simple synthetic trace
    trace = [0, 4, 8, 0, 32, 36, 0, 4, 40, 44, 0]
    simulate_access(trace)
