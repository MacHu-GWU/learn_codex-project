# -*- coding: utf-8 -*-

from learn_codex import api


def test():
    _ = api


if __name__ == "__main__":
    from learn_codex.tests import run_cov_test

    run_cov_test(
        __file__,
        "learn_codex.api",
        preview=False,
    )
