# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None, env=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True, env=env or os.environ)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (preserve *.rxt): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt"):
                print(f"🔒 Preserving marker: {item}")
                continue
            path = os.path.join(build_path, item)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
    else:
        os.makedirs(build_path, exist_ok=True)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"jsoncpp-{version}")
    if not os.path.isdir(src):
        print(f"🔁 Source missing: {src}, running get_source.sh")
        run_cmd("bash get_source.sh", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_package_py(source_path, install_path):
    src_pkg = os.path.join(source_path, "package.py")
    dst_pkg = os.path.join(install_path, "package.py")
    if os.path.isfile(src_pkg):
        print(f"📄 Copying package.py → {dst_pkg}")
        shutil.copy(src_pkg, dst_pkg)

def write_build_marker(build_path):
    marker = os.path.join(build_path, "build.rxt")
    open(marker, "a").close()
    print(f"📝 Touched build marker: {marker}")

def write_variant_file(build_path):
    vf = os.path.join(build_path, "variant.json")
    with open(vf, "w") as f:
        f.write("{}\n")
    print(f"📄 Wrote variant placeholder: {vf}")

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.9.5")
    src_dir = ensure_source(version, source_path)
    build_dir = os.path.join(build_path, "build-jsoncpp")
    install_dir = f"/core/Linux/APPZ/packages/libjsoncpp/{version}"

    # 1) 클린업
    clean_build_dir(build_dir)
    if "install" in targets:
        clean_install_dir(install_dir)

    os.makedirs(build_dir, exist_ok=True)

    # 2) CMake configure & build
    cmake_cmd = (
        f"cmake {src_dir} "
        f"-DCMAKE_INSTALL_PREFIX={install_dir} "
        f"-DBUILD_SHARED_LIBS=ON"
    )
    run_cmd(cmake_cmd, cwd=build_dir)
    run_cmd("make -j$(nproc)", cwd=build_dir)

    # 3) install 단계
    if "install" in targets:
        run_cmd("make install", cwd=build_dir)
        copy_package_py(source_path, install_dir)

    # 4) 마커 & 변형 정보
    write_build_marker(build_dir)
    write_variant_file(build_dir)

    print(f"✅ libjsoncpp-{version} build & install completed: {install_dir}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

