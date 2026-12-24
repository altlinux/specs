%define abiversion 1.13
%define runtime_prefix %_libdir/%name/%abiversion

Name: julia
Version: 1.13.5
Release: alt1

ExcludeArch: %ix86

Summary: High-level, high-performance dynamic programming language

License: MIT and BSD-3-Clause and Apache-2.0 WITH LLVM-exception
Group: Development/Other
Url: https://julialang.org/
# Source-url: https://github.com/JuliaLang/julia/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
# Source1-script: julia-source-cache.sh
Source1: %name-sources-%version.tar
Source2: julia-build-options
Patch0: julia-no-generated-docs.patch
Patch1: julia-loader-realpath.patch
Patch2: julia-system-lapack.patch
Patch3: julia-system-gmpxx.patch
Patch4: julia-system-suitesparse.patch
Patch5: julia-system-libgcc-linker-script.patch

BuildRequires: gcc-c++ gcc-fortran rpm-build-cmake python3 perl patchelf
BuildRequires: llvm20.1 llvm20.1-devel lld20.1
# llvm-config lists libxml2 when linking the static LLVM support libraries.
BuildRequires: pkgconfig(libxml-2.0)
# Executable discovery uses /proc; REPL precompilation opens a pseudo-terminal.
BuildRequires: /proc /dev/pts
BuildRequires: /usr/bin/7z /usr/bin/zstd /usr/bin/which
BuildRequires: pkgconfig(libpcre2-8) pkgconfig(gmp) pkgconfig(gmpxx) pkgconfig(mpfr)
BuildRequires: pkgconfig(openblas) pkgconfig(lapack)
BuildRequires: pkgconfig(SuiteSparse_config) pkgconfig(libgit2)
BuildRequires: pkgconfig(libcurl) pkgconfig(libssh2) pkgconfig(openssl)
BuildRequires: pkgconfig(libnghttp2) pkgconfig(libutf8proc)
BuildRequires: pkgconfig(zlib) pkgconfig(libzstd) pkgconfig(libunwind)
# pkgconfig(openlibm) reports 0.8.0 even for the fixed 0.8.1 package.
BuildRequires: libopenlibm-devel >= 0.8.1-alt2

# Preserve Julia sysimage and cache checksums during RPM postprocessing.
%brp_strip_none %runtime_prefix/lib/julia/sys.so %runtime_prefix/lib/julia/libjulia-*.so* %runtime_prefix/share/julia/compiled/*
%add_debuginfo_skiplist %runtime_prefix/lib/julia/sys.so %runtime_prefix/lib/julia/libjulia-*.so* %runtime_prefix/share/julia/compiled/*
%add_findprov_lib_path %runtime_prefix/lib %runtime_prefix/lib/julia
# Generated images need the already loaded runtime; changing ELF paths would
# invalidate their checksums. Core ELF and system symlinks carry their deps.
%add_findprov_skiplist %runtime_prefix/lib/julia/sys.so %runtime_prefix/share/julia/compiled/*.so
%add_findreq_skiplist %runtime_prefix/lib/julia/sys.so %runtime_prefix/share/julia/compiled/*.so
# LLVM lit configuration is test data, not importable Python runtime modules.
%add_findprov_skiplist %runtime_prefix/share/julia/test/clangsa/lit.cfg.py %runtime_prefix/share/julia/test/llvmpasses/lit.cfg.py
%add_findreq_skiplist %runtime_prefix/share/julia/test/clangsa/lit.cfg.py %runtime_prefix/share/julia/test/llvmpasses/lit.cfg.py
# Developer generators are Bash/Julia polyglots, not runtime shell programs;
# shell.req cannot parse their Julia bodies as shell dependency declarations.
%add_findreq_skiplist %runtime_prefix/share/julia/base/JuliaSyntax/sysimage/compile.jl %runtime_prefix/share/julia/stdlib/v1.13/SparseArrays/gen/generator.jl
# FindPackage canonicalizes merged-/usr aliases to /usr, but these four
# libraries are owned under /lib in Sisyphus. Preserve their file dependencies.
%filter_from_requires s#^%_libdir/\(libcrypto\.so\.3\|libgcc_s\.so\.1\|libpcre2-8\.so\.0\|libssl\.so\.3\)$#/%_lib/\1#
# debuginfo.req resolves the private symlinks to system libraries through the
# Julia RPATH into .debug paths nobody owns; debug64(SONAME) already covers them.
%filter_from_requires \#^/usr/lib/debug%runtime_prefix/lib/julia/#d

%description
Julia is a high-level, high-performance dynamic language for technical
computing, with a just-in-time compiler and a standard library for numerical
computation, linear algebra and package management.

%package -n lib%name%abiversion
Summary: Julia runtime and embedding library
Group: System/Libraries
# The old OpenLibm ABI matches but dlopen fails on its executable-stack flag.
Conflicts: libopenlibm4 < 0.8.1-alt2
Requires: /usr/bin/lld-20 /usr/bin/dsymutil-20

%description -n lib%name%abiversion
The Julia shared library and its ABI-specific interpreter, compiler and
standard library for embedding Julia in other applications.

%package -n lib%name-devel
Summary: Development files for embedding Julia
Group: Development/C

%description -n lib%name-devel
Headers and library links for embedding Julia in C and C++ applications.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
tar -xf %SOURCE1
cp %SOURCE2 Make.options

%build
mapfile -t options < Make.options
export JULIA_CPU_THREADS=%__nprocs JULIA_NUM_THREADS=2 JULIA_NUM_PRECOMPILE_TASKS=2 JULIA_IMAGE_THREADS=2
# Retain Julia's private tool locations as links to the versioned system tools.
mkdir -p usr/tools
ln -s %_bindir/lld-20 usr/tools/lld
ln -s %_bindir/dsymutil-20 usr/tools/dsymutil
# ALT OpenBLAS/SuiteSparse use LP64; upstream supports USE_BLAS64=0.
make %?_smp_mflags "${options[@]}" prefix=%runtime_prefix includedir=%_includedir \
    sysconfdir=%_sysconfdir/%name-%abiversion man1dir=%_man1dir NO_GIT=1 JLDOWNLOAD=/bin/false release

%install
mapfile -t options < Make.options
export JULIA_CPU_THREADS=%__nprocs JULIA_NUM_THREADS=2 JULIA_NUM_PRECOMPILE_TASKS=2 JULIA_IMAGE_THREADS=2
make %?_smp_mflags "${options[@]}" prefix=%runtime_prefix includedir=%_includedir \
    sysconfdir=%_sysconfdir/%name-%abiversion man1dir=%_man1dir NO_GIT=1 JLDOWNLOAD=/bin/false DESTDIR=%buildroot install

# Select this ABI for the public CLI and embedding linker names.
install -d %buildroot%_bindir %buildroot%_libdir
ln -sr %buildroot%runtime_prefix/bin/julia %buildroot%_bindir/julia
ln -sr %buildroot%runtime_prefix/lib/libjulia.so.%abiversion \
    %buildroot%_libdir/libjulia.so.%abiversion
ln -s libjulia.so.%abiversion %buildroot%_libdir/libjulia.so
# Resolve merged-/usr aliases to package-owned paths, which also work on
# systems where /lib and /usr/lib are distinct. Do not copy system libraries.
python3 - <<'PY_SYSTEM_LIBRARIES'
import os
import posixpath
import subprocess
from pathlib import Path

owned = set(subprocess.check_output(
    ["rpm", "-qa", "--qf", "[%%{FILENAMES}\n]"], text=True).splitlines())
root_libdir = "/%_lib"
usr_libdir = "%_libdir"
private_libdir = Path(os.environ["RPM_BUILD_ROOT"] + "%runtime_prefix/lib/julia")
for link in private_libdir.glob("lib*.so*"):
    if not link.is_symlink():
        continue
    old = os.readlink(link)
    if not old.startswith("/"):
        continue
    target = posixpath.normpath(old)
    if target.startswith(root_libdir + "/"):
        alternate = usr_libdir + target[len(root_libdir):]
    elif target.startswith(usr_libdir + "/"):
        alternate = root_libdir + target[len(usr_libdir):]
    else:
        continue
    if target not in owned:
        if alternate not in owned:
            raise RuntimeError(f"No package owns the system library {target}")
        target = alternate
    if old != target:
        print(f"{link.name}: {old} -> {target}")
        link.unlink()
        link.symlink_to(target)
PY_SYSTEM_LIBRARIES
ln -sfn /usr/share/ca-certificates/ca-bundle.crt %buildroot%runtime_prefix/share/julia/cert.pem
install -Dm644 contrib/julia.svg %buildroot%_datadir/pixmaps/julia.svg
install -Dm644 contrib/julia.desktop %buildroot%_desktopdir/julia.desktop
# These are build-tree test helpers, not part of the installed runtime.
rm -f %buildroot%runtime_prefix/lib/julia/libccall* %buildroot%runtime_prefix/lib/julia/libllvmcalltest*
# Installed helpers must use their own ABI even when another CLI is selected.
find %buildroot%runtime_prefix -type f -name '*.jl' -exec \
    sed -i '1s|^#! */usr/bin/env julia$|#!%runtime_prefix/bin/julia|;1s|^#! */usr/bin/julia$|#!%runtime_prefix/bin/julia|' {} +

%check
usr/bin/julia --startup-file=no -e 'println(1+1); @assert 1+1 == 2'
JULIA_PKG_OFFLINE=true JULIA_PKG_SERVER= usr/bin/julia --startup-file=no -e \
    'using LinearAlgebra, SparseArrays, Pkg; A=[4.0 1.0; 1.0 3.0]; b=[1.0, 2.0]; @assert A*(A\b) ≈ b; @assert Matrix(sparse(A)) == A; Pkg.offline(true)'

%files
%doc LICENSE.md README.md NEWS.md
%_bindir/julia
%_man1dir/julia.1*
%_desktopdir/julia.desktop
%_datadir/pixmaps/julia.svg

%files -n lib%name%abiversion
%_libdir/libjulia.so.%abiversion
%dir %_libdir/%name
%runtime_prefix/
%dir %_sysconfdir/%name-%abiversion
%dir %_sysconfdir/%name-%abiversion/julia
%config(noreplace) %_sysconfdir/%name-%abiversion/julia/startup.jl

%files -n lib%name-devel
%_includedir/julia/
%_libdir/libjulia.so

%changelog
* Sun Dec 13 2026 Vitaly Lipatov <lav@altlinux.ru> 1.13.5-alt1
- initial build for Sisyphus.
- exclude ix86: upstream libblastrampoline lacks i586 trampolines.

