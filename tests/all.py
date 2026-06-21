# -*- coding: utf-8 -*-

if __name__ == "__main__":
    from learn_codex.tests import run_cov_test

    run_cov_test(
        __file__,
        "learn_codex",
        is_folder=True,
        preview=False,
    )
