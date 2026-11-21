import importlib.metadata
from .bpe import bpe_state, init_vocab, pre_tokenize, compute_merge
from .pretokenization_example import find_chunk_boundaries
from .multiprocessing_utils import split_chunk_multi, pre_tokenize_multi

try:
    __version__ = importlib.metadata.version("cs336_basics")
except importlib.metadata.PackageNotFoundError:
    pass
