"""环境自检：依赖可导入、版本可见。"""

import matplotlib
import numpy as np
import scipy


def test_imports():
    assert np.__version__
    assert scipy.__version__
    assert matplotlib.__version__
