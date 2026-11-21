from typing import BinaryIO
from multiprocessing import Process
from collections import Counter
import regex as re

def split_chunk_multi(range: tuple, 
                      f: BinaryIO,
                      id: int,
                      chunk: list[str]) -> None:
    """
    Split the input file into chunks for parallel processing.
    Returns a list of (start, end) byte offsets for each chunk.
    """
    start, end = range
    f.seek(start)
    chunk[id] = f.read(end - start).decode("utf-8", errors="ignore")

def pre_tokenize_multi(id: int, chunk: str, counters: list[Counter]) -> None:
    """
    Pre-tokenize the given chunk and update the counter with token frequencies.
    """
    # Implement your pre-tokenization logic here
    
    PAT = r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""
    re.finditer(PAT, chunk)
    # TODO：不对，我们要在bytes水平上预分词？？到底什么时候用str，什么时候用bytes呢（包括之前的pipeline）？？

    

    pass

    
    

