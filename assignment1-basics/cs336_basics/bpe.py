import os
from . import find_chunk_boundaries, split_chunk_multi, pre_tokenize_multi
from dataclasses import dataclass, field
from collections import Counter
from multiprocessing import Pool, cpu_count, Process


def _split_chunk(input_path: str | os.PathLike) -> list[str]:
    ## we need parallel!! PARALLEL in every chunk.
    """
        # The following is a serial implementation, but you can parallelize this
        # by sending each start/end pair to a set of processes.
        for start, end in zip(boundaries[:-1], boundaries[1:]): # pretty amazing.
            f.seek(start)
            chunk = f.read(end - start).decode("utf-8", errors="ignore") # why return a string?
    """

    num_processes = cpu_count()
    chunks = []
    with open(input_path, "rb") as f: # type: ignore
        boundaries = find_chunk_boundaries(f, num_processes, b"<|endoftext|>")
        boundaries_range = [(start, end) for start, end in zip(boundaries[:-1], boundaries[1:])]
        for i, (start, end) in enumerate(boundaries_range):
            process_split = Process(target=split_chunk_multi, 
                                    args=((start, end), f, i, chunks), 
                                    name=f'split_sub_{i}')
            process_split.start()
        assert len(chunks) == len(boundaries_range), "Number of chunks should match"
    return chunks

def _special_token(special_tokens: list[bytes], chunk: list[str]) -> None:
    # make special token hard border

    
    """
    为什么要在这里做特殊token的处理呢？
    在后面预分词的时候做一个索引，一旦遇到特殊token就当作边界，不就可以了吗。没懂 
    """
    

def _pre_tokenize(chunks: list[bytes]) -> Counter:
    # Run pre-tokenization on your chunk and store the counts for each pre-token
    pre_token_counters = []

    for i, chunk in enumerate(chunks):
        # Perform pre-tokenization logic here
        Process_pre = Process(target=pre_tokenize_multi, 
                              args=(i, chunk, pre_token_counter), 
                              name=f'pre_token_sub_{i}')
        Process_pre.start()

    pre_token_counter = pre_token_counters[0]
    return pre_token_counter

def _count_tokens():
# compute the frequency of each pre-token in a chunk, return a counter object. NO LOOP.



@dataclass
class bpe_state:
    input_path: str | os.PathLike
    vocab_size: int
    special_tokens: list[bytes] = field(default_factory=list)
    vocab: dict[int, bytes] = field(default_factory=dict)
    merges: list[tuple[bytes, bytes]] = field(default_factory=list)
    pre_token_counter: Counter = field(default_factory=Counter)

def init_vocab(state: bpe_state): 
    # init a utf-8 alphabet without special tokens
    state.vocab = {i: bytes([i]) for i in range(256)}

def pre_tokenize(state: bpe_state): 
    # 1. load dataset
    # 2. split the dataset into chunks by exist scripts
    # 3. make special token hard border
    # 4. pre-token by regex and output it


def compute_merge(state: bpe_state): 
    # define a outer loop to compute the merge pairs and update the vocab and merges, up to vocab_size;
    # inner loop: we should add the every two-token-pair frequency to a counter, 
    # then find the most common pair and use it to replace(build a index, how to do? ) the original tokens, 
    # with recording the merges
    # ulti, return the vocab and merges
    pass



