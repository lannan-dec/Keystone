import re

import keystone


def test_version_is_semver():
    assert re.fullmatch(r"\d+\.\d+\.\d+", keystone.__version__)
