import os
from . import find_chunk_boundaries
from dataclasses import dataclass, field
from collections import Counter
from multiprocessing import Pool

def _pre_tokenize(path: str | os.PathLike,
                  start, end, 
                  special_tokens: list[bytes]) -> Counter:
    

    return Counter()  # Placeholder for actual implementation

@dataclass
class bpe_state:
    input_path: str | os.PathLike
    vocab_size: int
    special_tokens: list[bytes] = field(default_factory=list)
    vocab: dict[int, bytes] = field(default_factory=dict)
    merges: list[tuple[bytes, bytes]] = field(default_factory=list)
    pre_token_counter: Counter = field(default_factory=Counter)

def init_vocab(state: bpe_state) -> None:
    # init a utf-8 alphabet with special tokens
    state.vocab = {i: bytes([i]) for i in range(256)}

def pre_tokenize(state: bpe_state) -> None:

    num_processes = 4

    with open(state.input_path, "rb") as f:
        boundaries = find_chunk_boundaries(f, num_processes, b"<|endoftext|>")        

    # make special token hard border
    with Pool(num_processes) as pool:
        task = [(state.input_path, start, end, state.special_tokens)
                for start, end in zip(boundaries[:-1], boundaries[1:])]
        pre_token_counters = pool.starmap(_pre_tokenize, task)

    # this step isn't best for space and time usage, but it is simple and works for now. We can improve it later.
    for counter in pre_token_counters:
        state.pre_token_counter.update(counter)


def compute_merge(state: bpe_state): 
    # define a outer loop to compute the merge pairs and update the vocab and merges, up to vocab_size;
    # inner loop: we should add the every two-token-pair frequency to a counter, 
    # then find the most common pair and use it to replace(build a index, how to do? ) the original tokens, 
    # with recording the merges
    # ulti, return the vocab and merges
    pass



