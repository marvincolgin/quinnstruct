"""Classic data structures, written for Code Fellows 401 in 2019 and kept current."""

from importlib.metadata import PackageNotFoundError, version

from ._compat import NotFoundError
from .graph import Edge, Graph, Vertex
from .hashtable import HashTable
from .linklist import LinkList, LinkNode
from .queue import Queue
from .stack import Stack
from .tree import BinarySearchTree, BinaryTree, ComparisonSign, Node, TraverseMethod

try:
    __version__ = version("QuinnStruct")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0+unknown"

__all__ = [
    "BinarySearchTree",
    "BinaryTree",
    "ComparisonSign",
    "Edge",
    "Graph",
    "HashTable",
    "LinkList",
    "LinkNode",
    "Node",
    "NotFoundError",
    "Queue",
    "Stack",
    "TraverseMethod",
    "Vertex",
    "__version__",
]
