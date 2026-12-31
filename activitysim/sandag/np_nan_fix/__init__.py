"""Restore numpy.NaN for ActivitySim 1.6.0.

ActivitySim 1.6.0 requires NumPy 2, but its school escorting model still uses
numpy.NaN, which NumPy 2 removed. Load this package with --ext np_nan_fix to
put the name back as an alias of numpy.nan. It changes nothing else.
"""

import numpy

numpy.NaN = numpy.nan
