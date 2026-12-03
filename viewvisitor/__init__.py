# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import utilo

import utilotest
from viewvisitor.fixture import base_url
from viewvisitor.fixture import driver
from viewvisitor.fixture import selenium_driver  # pylint:disable=W0611

sdriver = selenium_driver

ROOT = utilo.join(utilotest.ROOT, 'viewvisitor')

FIREFOX_DRIVER = utilo.join(ROOT, 'fuchs/geckodriver.exe')
FIREFOX_BINARY = os.getenv('FIREFOX_BINARY', default=None)
