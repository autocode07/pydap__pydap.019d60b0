"""A DDS parser."""

import re

import numpy as np

from pydap.parsers import SimpleParser
from pydap.model import (DatasetType, BaseType,
                         SequenceType, StructureType,
                         GridType)
from pydap.lib import quote, STRING


typemap = {
    'byte':    np.dtype("B"),
    'int':     np.dtype(">i4"),
    'uint':    np.dtype(">u4"),
    'int16':   np.dtype(">i4"),
    'uint16':  np.dtype(">u4"),
    'int32':   np.dtype(">i4"),
    'uint32':  np.dtype(">u4"),
    'float32': np.dtype(">f4"),
    'float64': np.dtype(">f8"),
    'string':  np.dtype(STRING),  # default is "|S128"
    'url':     np.dtype(STRING),
    }
constructors = ('grid', 'sequence', 'structure')
name_regexp = '[\w%!~"\'\*-]+'


class DDSParser(SimpleParser):
    """A parser for the DDS."""

    def __init__(self, dds):
        """TODO: Implement this function"""
        pass

    def consume(self, regexp):
        """Consume and return a token."""
        """TODO: Implement this function"""
        pass

    def parse(self):
        """Parse the DAS, returning a dataset."""
        """TODO: Implement this function"""
        pass

    def declaration(self):
        """Parse and return a declaration."""
        """TODO: Implement this function"""
        pass

    def base(self):
        """Parse a base variable, returning a ``BaseType``."""
        """TODO: Implement this function"""
        pass

    def dimensions(self):
        """Parse variable dimensions, returning tuples of dimensions/names."""
        """TODO: Implement this function"""
        pass

    def sequence(self):
        """Parse a DAS sequence, returning a ``SequenceType``."""
        """TODO: Implement this function"""
        pass

    def structure(self):
        """Parse a DAP structure, returning a ``StructureType``."""
        """TODO: Implement this function"""
        pass

    def grid(self):
        """Parse a DAP grid, returning a ``GridType``."""
        """TODO: Implement this function"""
        pass


def build_dataset(dds):
    """Return a dataset object from a DDS representation."""
    return DDSParser(dds).parse()


class DummyData(object):
    def __init__(self, dtype, shape):
        self.dtype = dtype
        self.shape = shape
