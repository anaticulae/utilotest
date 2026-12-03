# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os
import sys

import configos
import pytest
import selenium
import selenium.webdriver
import selenium.webdriver.chrome.options
import utilo

import viewvisitor

linux = not sys.platform.startswith("win")


@pytest.fixture(scope='session')
def selenium_driver():
    # TODO: REMOVE LATER?
    if linux:
        pytest.skip('install selenium on linux.')
    if viewvisitor.FIREFOX_BINARY is None:
        utilo.error('DEFINE `FIREFOX_BINARY`')
        sys.exit(utilo.FAILURE)
    add_firefox_path()
    firefox = selenium.webdriver.Firefox(
        firefox_binary=viewvisitor.FIREFOX_BINARY,
        executable_path=viewvisitor.FIREFOX_DRIVER,
    )
    yield firefox
    # Teardown
    firefox.quit()


def add_firefox_path():
    # TODO: REMOVE LATER?
    for item in (viewvisitor.FIREFOX_BINARY, viewvisitor.FIREFOX_DRIVER):
        utilo.exists_assert(item)
        base = utilo.path_parent(item)
        configos.env_path_append(base)


@pytest.fixture(scope="session")
def base_url():
    return os.getenv(
        "BASE_URL",
        "http://localhost:18080",
    )


@pytest.fixture(scope="session")
def driver():
    options = selenium.webdriver.chrome.options.Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    selenium_url = os.getenv(
        "SELENIUM_URL",
        "http://localhost:4444/wd/hub",
    )
    browser = selenium.webdriver.Remote(
        command_executor=selenium_url,
        options=options,
    )
    yield browser
    browser.quit()
