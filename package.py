# -*- coding: utf-8 -*-
name        = "libjsoncpp"
version     = "1.9.5"
authors     = ["Open Source"]
description = "A C++ library for interacting with JSON."

build_requires = [
    "gcc-11.5.0",
    "cmake-3.26.5"
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")

