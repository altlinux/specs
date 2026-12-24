# Lean bootstraps a large generated C tree; avoid a second LTO link pass.
%define optflags_lto %nil

Name: lean4
Version: 4.37.1
Release: alt2

Summary: Lean theorem prover and programming language with Lake

License: Apache-2.0 AND MIT AND Zlib AND Unicode-3.0
Group: Development/Functional
URL: https://github.com/leanprover/lean4
# i586 uses x87 evaluation; Lean requires FLT_EVAL_METHOD == 0.
ExcludeArch: %ix86
# Source-url: https://github.com/leanprover/lean4/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
# Source1-url: https://github.com/digama0/leangz/archive/refs/tags/v0.1.20.tar.gz
Source1: leangz-0.1.20.tar
Source2: %name-development-%version.tar
Source3: config.toml
Patch0: cadical-3.1.patch
Patch1: cadical-shared.patch

# leanc embeds linker arguments for these system development libraries.
# They are needed when users build native Lean programs, beyond ELF deps.
Requires: /usr/bin/clang /usr/bin/cadical /usr/bin/make /usr/bin/find
Requires: libcadical-devel libstdc++-devel libgmp-devel libuv-devel libssl-devel
Requires: leangz

BuildRequires(pre): rpm-macros-cmake rpm-macros-rust
BuildRequires: rpm-build-cmake rpm-build-rust /proc
BuildRequires: gcc-c++ /usr/bin/clang /usr/bin/clang++ /usr/bin/pkg-config
BuildRequires: libgmp-devel >= 6.3.0 libuv-devel libssl-devel
BuildRequires: cadical libcadical-devel >= 3.1.1 libzstd-devel
BuildRequires: git-core ctest python3 perl

%description
Lean is a functional programming language and interactive theorem prover.
This package includes the compiler, the standard library, FFI headers,
and the Lake build system. The compiler is bootstrapped from the generated
C sources distributed with Lean, without downloading a binary toolchain.

%prep
%setup -a1 -a2
%patch0 -p1
%patch1 -p1
install -D %SOURCE3 leangz-0.1.20/.cargo/config.toml

%build
# The superbuild forwards only untyped CMake options to stage1.
export CFLAGS="%optflags" CXXFLAGS="%optflags"
pushd leangz-0.1.20
export ZSTD_SYS_USE_PKG_CONFIG=1
%rust_build --bin leantar
popd
# Preserve symbols for RPM to generate complete private-library debuginfo.
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ \
    -DSTAGE0_CMAKE_C_COMPILER=clang -DSTAGE0_CMAKE_CXX_COMPILER=clang++ \
    -DLEANC_CC=clang \
    -DUSE_MIMALLOC=OFF -DUSE_GITHASH=OFF \
    -DLLVM=OFF -DUSE_LAKE_CACHE=OFF \
    -DSTRIP_BINARIES=OFF \
    -DCADICAL=%_bindir/cadical \
    -DCADICAL_LIB=%_libdir/libcadical.so \
    -DCADICAL_INCLUDE_DIR=%_includedir \
    -DINSTALL_CADICAL=OFF \
    -DLEANTAR="$PWD/leangz-0.1.20/target/release/leantar" -DINSTALL_LEANTAR=OFF \
    -DINSTALL_LICENSE=OFF \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON
%cmake_build

%check
cd %_cmake__builddir/stage1
# The full elaborator/benchmark suite is expensive; test doc parsing and
# representative native compilation and interpretation paths.
ctest --parallel %__nprocs --output-on-failure --no-tests=error --timeout 120 \
    -R '^(docparse/|compile/(append|array|nat|hello).*\.lean$)'

%install
# Install stage1 directly: the root install rule assumes a build-directory cwd.
DESTDIR="%buildroot" cmake --install "%_cmake__builddir/stage1"
# Install documentation explicitly so RPM does not replace the notice directory.
install -d %buildroot%_docdir/%name-%version
install -m644 LICENSE LICENSES README.md %buildroot%_docdir/%name-%version/
# Retain notices for the Rust code statically linked into leantar.
for crate in vendor/*; do
    for notice in "$crate"/LICENSE* "$crate"/COPYING*; do
        test -f "$notice" || continue
        install -D -m644 "$notice" \
            "%buildroot%_docdir/%name-%version/leantar/$(basename "$crate")/$(basename "$notice")"
    done
done
%files
%doc %_docdir/%name-%version
%_bindir/*
%_prefix/lib/lean
%_includedir/lean
%_datadir/lean
%_prefix/src/lean

%changelog
* Wed Dec 23 2026 Vitaly Lipatov <lav@altlinux.ru> 4.37.1-alt2
- fix build with CaDiCaL 3.1.
- link against shared CaDiCaL to avoid GOT overflow on aarch64.
- replace libcadical-devel-static with libcadical-devel in BuildRequires.

* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 4.37.1-alt1
- new version 4.37.1

* Wed Dec 16 2026 Vitaly Lipatov <lav@altlinux.ru> 4.37.0-alt1
- new version 4.37.0
- use the CaDiCaL 2.1 API.

* Fri Dec 04 2026 Vitaly Lipatov <lav@altlinux.ru> 4.36.0-alt1
- initial build for Sisyphus (ix86 excluded: x87 evaluation).

