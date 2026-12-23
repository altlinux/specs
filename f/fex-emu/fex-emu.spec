%define _unpackaged_files_terminate_build 1

# Bundled sources pinned by the FEX-2612.1 submodules (see .gear/rules)
%define drm_headers_commit 3e49836995c1dcb3df709440ad2f270b569c6a5f
%define jemalloc_glibc_commit 8436195ad5e1bc347d9b39743af3d29abee59f06
%define rpmalloc_commit ed227446afce6ff505b312bae1e10a3daaeeea39
%define cpp_optparse_commit 9f94388a339fcbb0bc95c17768eb786c85988f6e

Name: fex-emu
Version: 2612.1
Release: alt2

Summary: A fast usermode x86 and x86-64 emulator for Arm64 Linux
License: MIT
Group: Emulators

Url: https://fex-emu.com
Vcs: https://github.com/FEX-Emu/FEX

ExclusiveArch: aarch64

# https://github.com/FEX-Emu/FEX/archive/FEX-%version/FEX-FEX-%version.tar.gz
Source0: FEX-FEX-%version.tar
# https://github.com/FEX-Emu/drm-headers/archive/%drm_headers_commit/drm-headers-%drm_headers_commit.tar.gz
Source1: drm-headers-%drm_headers_commit.tar
# https://github.com/FEX-Emu/jemalloc/archive/%jemalloc_glibc_commit/jemalloc-%jemalloc_glibc_commit.tar.gz
Source2: jemalloc-%jemalloc_glibc_commit.tar
# https://github.com/FEX-Emu/rpmalloc/archive/%rpmalloc_commit/rpmalloc-%rpmalloc_commit.tar.gz
Source3: rpmalloc-%rpmalloc_commit.tar
# https://github.com/Sonicadvance1/cpp-optparse/archive/%cpp_optparse_commit/cpp-optparse-%cpp_optparse_commit.tar.gz
Source4: cpp-optparse-%cpp_optparse_commit.tar

BuildRequires: rpm-build-cmake ninja-build
BuildRequires: clang lld llvm
BuildRequires: git-core
BuildRequires: libgdb-devel
BuildRequires: libfmt-devel librange-v3-devel libunordered_dense-devel pkgconfig(libxxhash)
BuildRequires: python3-module-packaging python3-module-setuptools
BuildRequires: qt6-base-devel qt6-declarative-devel

Requires: curl squashfuse squashfs-tools erofs-utils

# FEX CMake tunes the build for the BUILD host CPU unless the flags already
# carry -mcpu/-mtune (TUNE_CPU logic in CMakeLists.txt): aarch64_fit_native
# picks the build host CPU (Ampere1a on girar aarch64 builders) and the
# emitted instructions (stlur etc., ARMv8.8/8.9) SIGILL on Cortex-A76-class
# hosts (RK3588 etc.) at first guest code execution. -mcpu=generic skips the
# host tuning; -march=armv8-a+crc is FEX's own generic CPU baseline.
%add_optflags -mcpu=generic -march=armv8-a+crc

%description
FEX allows you to run x86 applications on ARM64 Linux devices, similar to
qemu-user and box64. It offers broad compatibility with both 32-bit and 64-bit
binaries, and it can be used alongside Wine/Proton to play Windows games.

It supports forwarding API calls to host system libraries like OpenGL or Vulkan
to reduce emulation overhead. An experimental code cache helps minimize in-game
stuttering as much as possible. Furthermore, a per-app configuration system
allows tweaking performance per game, e.g. by skipping costly memory model
emulation. We also provide a user-friendly FEXConfig GUI to explore and change
these settings.

%package devel
Summary: Development headers for FEX
Group: Development/C

%description devel
Development headers for FEX.

%package doc
Summary: Documentation for FEX
Group: Documentation

%description doc
Documentation for FEX.

%prep
%setup -n FEX-FEX-%version -b 1 -b 2 -b 3 -b 4

%__mv -Tf ../drm-headers-%drm_headers_commit External/drm-headers
%__mv -Tf ../jemalloc-%jemalloc_glibc_commit External/jemalloc_glibc
%__mv -Tf ../rpmalloc-%rpmalloc_commit External/rpmalloc
%__mv -Tf ../cpp-optparse-%cpp_optparse_commit Source/Common/cpp-optparse

# The FEX executables link FEXCore statically; the shared library is not
# self-contained (its symbols resolve from the executables) and is of no use
# inside the package, so its install is dropped
sed -i FEXCore/Source/CMakeLists.txt \
    -e '/install(TARGETS ${PROJECT_NAME}_shared LIBRARY/,/COMPONENT Libraries)/d'
# erofsfuse lives in %_sbindir, which is absent from the default user PATH
sed -i Source/Tools/FEXServer/SquashFS.cpp \
    -e 's|argv\[0\] = EroFS ? "erofsfuse"|argv[0] = EroFS ? "%_sbindir/erofsfuse"|'

%build
export CC=clang
export CXX=clang++

%cmake \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DUSE_LINKER=lld \
  -DENABLE_LTO=True \
  -DBUILD_TESTING=False \
  -DENABLE_ASSERTIONS=False \
  -DENABLE_OFFLINE_TELEMETRY=False \
  -DENABLE_CCACHE=False \
  -DENABLE_GDB_SYMBOLS=True \
  -DOVERRIDE_VERSION=%version \
  -G Ninja

%cmake_build

%install
%cmake_install
%__mkdir_p %buildroot%_datadir/fex-emu/{RootFS,overlays}

%files
%doc LICENSE
%_bindir/FEX*
%_binfmtdir/FEX-*
%_libdir/gdb/libFEXGDBReader.so
%_datadir/fex-emu/

%files devel
%_includedir/FEXCore

%files doc
%doc Readme.md docs/
%doc %_man1dir/FEX.1.*

%post
%binfmt_apply %_binfmtdir/FEX-x86.conf %_binfmtdir/FEX-x86_64.conf

%postun
if [ $1 -eq 0 ]; then
  /bin/systemctl try-restart systemd-binfmt.service ||:
fi

%changelog
* Wed Dec 23 2026 Nazarov Denis <nenderus@altlinux.org> 2612.1-alt2
- Pin the CPU baseline (-mcpu=generic -march=armv8-a+crc): FEX CMake tunes
  the build for the BUILD host CPU (aarch64_fit_native picks the build
  host, e.g. Ampere1a on distro aarch64 builders), and the emitted
  instructions (stlur etc.) SIGILL on Cortex-A76-class hosts (RK3588 etc.)
  at first guest code execution.
- FEXServer: exec erofsfuse by absolute path (%_sbindir) - it is absent
  from the default user PATH, which broke the RootFS mount.
- Keep RelWithDebInfo build type (same -O2 optimization as Release, keeps
  debug info for crash forensics).

* Tue Dec 15 2026 Nazarov Denis <nenderus@altlinux.org> 2612.1-alt1
- Initial build for ALT Linux.
