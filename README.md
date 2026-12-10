# Repository Coverage

[Full report](https://htmlpreview.github.io/?https://github.com/dahlb/hatch_rest_api/blob/python-coverage-comment-action-data/htmlcov/index.html)

| Name                                               |    Stmts |     Miss |   Branch |   BrPart |   Cover |   Missing |
|--------------------------------------------------- | -------: | -------: | -------: | -------: | ------: | --------: |
| src/hatch\_rest\_api/\_\_init\_\_.py               |       17 |        0 |        0 |        0 |    100% |           |
| src/hatch\_rest\_api/\_awscrt\_compat.py           |       21 |        0 |        4 |        0 |    100% |           |
| src/hatch\_rest\_api/aws\_http.py                  |       26 |        0 |        2 |        0 |    100% |           |
| src/hatch\_rest\_api/callbacks.py                  |       20 |        0 |        8 |        0 |    100% |           |
| src/hatch\_rest\_api/const.py                      |      155 |        0 |        0 |        0 |    100% |           |
| src/hatch\_rest\_api/contentful.py                 |       46 |        3 |        8 |        1 |     93% |83, 100-101 |
| src/hatch\_rest\_api/errors.py                     |        5 |        0 |        0 |        0 |    100% |           |
| src/hatch\_rest\_api/hatch.py                      |      177 |       23 |       20 |        3 |     87% |52, 68-69, 139, 233-241, 245-253, 350-\>376, 359-\>376, 361-368, 527-528 |
| src/hatch\_rest\_api/iot\_device.py                |      149 |        0 |       52 |        0 |    100% |           |
| src/hatch\_rest\_api/rest\_baby.py                 |       30 |        0 |        4 |        0 |    100% |           |
| src/hatch\_rest\_api/rest\_iot.py                  |       31 |        0 |        6 |        0 |    100% |           |
| src/hatch\_rest\_api/rest\_mini.py                 |       35 |        0 |       12 |        0 |    100% |           |
| src/hatch\_rest\_api/rest\_plus.py                 |       61 |        0 |       26 |        0 |    100% |           |
| src/hatch\_rest\_api/restore.py                    |      393 |       19 |      100 |       26 |     91% |135, 138-139, 152, 193-194, 292-\>298, 379, 386, 505, 510-\>509, 512, 517-\>516, 519, 538-\>541, 541-\>543, 559-\>561, 573, 578-\>577, 580, 592-\>595, 597-\>exit, 633-\>635, 635-\>637, 637-\>exit, 754, 767, 883-\>886, 887-\>889, 924-925, 956-957 |
| src/hatch\_rest\_api/restore\_iot.py               |       16 |        0 |        2 |        0 |    100% |           |
| src/hatch\_rest\_api/restore\_v4.py                |        2 |        0 |        0 |        0 |    100% |           |
| src/hatch\_rest\_api/restore\_v5.py                |       94 |        0 |       28 |        0 |    100% |           |
| src/hatch\_rest\_api/scheduled\_routine.py         |      234 |       40 |       96 |       26 |     78% |81, 123, 174, 202, 249, 251, 253, 268, 276, 290-291, 336, 340, 344, 375, 388, 390, 392, 479-480, 482, 492, 509-534, 552-553, 555, 568, 582, 587 |
| src/hatch\_rest\_api/shadow\_client\_subscriber.py |      124 |        5 |       28 |        8 |     91% |59, 95-\>97, 97-\>99, 195-201, 202-\>exit, 210, 211-\>exit, 213, 215-\>exit |
| src/hatch\_rest\_api/types.py                      |        3 |        0 |        0 |        0 |    100% |           |
| src/hatch\_rest\_api/util.py                       |       48 |        1 |       22 |        1 |     97% |        33 |
| src/hatch\_rest\_api/util\_bootstrap.py            |      226 |       46 |       64 |       17 |     78% |114-115, 118, 123-\>125, 173, 247-249, 254, 259, 264, 269, 276, 302, 314, 326, 338, 374-377, 393-396, 468-481, 492-497, 499-542 |
| src/hatch\_rest\_api/util\_http.py                 |       48 |        0 |        8 |        0 |    100% |           |
| **TOTAL**                                          | **1961** |  **137** |  **490** |   **82** | **91%** |           |


## Setup coverage badge

Below are examples of the badges you can use in your main branch `README` file.

### Direct image

[![Coverage badge](https://raw.githubusercontent.com/dahlb/hatch_rest_api/python-coverage-comment-action-data/badge.svg)](https://htmlpreview.github.io/?https://github.com/dahlb/hatch_rest_api/blob/python-coverage-comment-action-data/htmlcov/index.html)

This is the one to use if your repository is private or if you don't want to customize anything.

### [Shields.io](https://shields.io) Json Endpoint

[![Coverage badge](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/dahlb/hatch_rest_api/python-coverage-comment-action-data/endpoint.json)](https://htmlpreview.github.io/?https://github.com/dahlb/hatch_rest_api/blob/python-coverage-comment-action-data/htmlcov/index.html)

Using this one will allow you to [customize](https://shields.io/endpoint) the look of your badge.
It won't work with private repositories. It won't be refreshed more than once per five minutes.

### [Shields.io](https://shields.io) Dynamic Badge

[![Coverage badge](https://img.shields.io/badge/dynamic/json?color=brightgreen&label=coverage&query=%24.message&url=https%3A%2F%2Fraw.githubusercontent.com%2Fdahlb%2Fhatch_rest_api%2Fpython-coverage-comment-action-data%2Fendpoint.json)](https://htmlpreview.github.io/?https://github.com/dahlb/hatch_rest_api/blob/python-coverage-comment-action-data/htmlcov/index.html)

This one will always be the same color. It won't work for private repos. I'm not even sure why we included it.

## What is that?

This branch is part of the
[python-coverage-comment-action](https://github.com/marketplace/actions/python-coverage-comment)
GitHub Action. All the files in this branch are automatically generated and may be
overwritten at any moment.