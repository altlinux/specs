%ifarch x86_64
%def_with check
%else
# on most of the architectures, the support is
# not complete enough to pass the test suite.
%def_without check
%endif

%global commit0 f858c30bcb16f8effd5ff46996f0514539e17abc
%global shortcommit0 %(c=%commit0; echo ${c:0:7})

%define soversion %version

Name: cpuinfo
Version: 25.11.14
Release: alt2

Summary: A library to detect information about host CPU

License: BSD-2-Clause
Group: Development/C
Url: https://github.com/pytorch/cpuinfo

# Source0-url: %url/archive/%commit0/%name-%shortcommit0.tar.gz
Source0: cpuinfo-%version.tar
# so version YY.M.D
Patch0: 0001-cpuinfo-fedora-cmake-changes.patch

# Loongarch64 support (https://github.com/pytorch/cpuinfo/pull/273)
Patch101: 0001-Add-limited-support-for-LoongArch.patch
Patch102: 0002-Make-case-insensitive-on-proc-cpuinfo-for-LoongArch.patch
Patch103: 0003-Add-PTW-and-LSPW-isa-feature-support.patch
Patch104: 0004-LoongArch-Merge-hwcap.c-to-loongarch64-isa.c-for-sim.patch
Patch105: 0005-Rename-cpucfg-to-prid.patch
Patch106: 0006-Add-try_set_prid_by_cpucfg-to-set-prid-for-processor.patch
Patch107: 0007-Add-core-parse-and-set-smt_id.patch
Patch108: 0008-Fix-cache-stage-1.patch
Patch109: 0009-Refactor-detect-LoongArch-cores-clusters-packages.patch


BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
%if_with check
BuildRequires: /proc
BuildRequires: ctest
BuildRequires: libgtest-devel
%endif

Requires: libcpuinfo%soversion = %EVR

%description
cpuinfo is a library to detect essential for performance
optimization information about host CPU.

Features
* Cross-platform availability:
  * Linux, Windows, macOS, Android, and iOS operating systems
  * x86, x86-64, ARM, and ARM64 architectures
* Modern C/C++ interface
  * Thread-safe
  * No memory allocation after initialization
  * No exceptions thrown
* Detection of supported instruction sets, up to AVX512 (x86)
  and ARMv8.3 extensions
* Detection of SoC and core information:
  * Processor (SoC) name
  * Vendor and microarchitecture for each CPU core
  * ID (MIDR on ARM, CPUID leaf 1 EAX value on x86) for each CPU core
* Detection of cache information:
  * Cache type (instruction/data/unified), size and line size
  * Cache associativity
  * Cores and logical processors (hyper-threads) sharing the cache
* Detection of topology information (relative between logical
  processors, cores, and processor packages)
* Well-tested production-quality code:
  * 60+ mock tests based on data from real devices
  * Includes work-arounds for common bugs in hardware and OS kernels
  * Supports systems with heterogenous cores, such as big.LITTLE and Max.Med.Min
* Permissive open-source license (Simplified BSD)

%package -n libcpuinfo%soversion
Summary: Libraries for cpuinfo
Group: Development/C

%description -n libcpuinfo%soversion
cpuinfo is a library to detect essential for performance
optimization information about host CPU.

Features
* Cross-platform availability:
  * Linux, Windows, macOS, Android, and iOS operating systems
  * x86, x86-64, ARM, and ARM64 architectures
* Modern C/C++ interface
  * Thread-safe
  * No memory allocation after initialization
  * No exceptions thrown
* Detection of supported instruction sets, up to AVX512 (x86)
  and ARMv8.3 extensions
* Detection of SoC and core information:
  * Processor (SoC) name
  * Vendor and microarchitecture for each CPU core
  * ID (MIDR on ARM, CPUID leaf 1 EAX value on x86) for each CPU core
* Detection of cache information:
  * Cache type (instruction/data/unified), size and line size
  * Cache associativity
  * Cores and logical processors (hyper-threads) sharing the cache
* Detection of topology information (relative between logical
  processors, cores, and processor packages)
* Well-tested production-quality code:
  * 60+ mock tests based on data from real devices
  * Includes work-arounds for common bugs in hardware and OS kernels
  * Supports systems with heterogenous cores, such as big.LITTLE and Max.Med.Min
* Permissive open-source license (Simplified BSD)

%package -n libcpuinfo-devel
Summary: Headers and libraries for cpuinfo
Group: Development/C
Requires: libcpuinfo%soversion = %EVR

%description -n libcpuinfo-devel
This package contains the developement libraries and headers
for cpuinfo.

%prep
%setup -q -n cpuinfo-%version
%autopatch -p1

# Patch the version patch
%__subst 's@cpuinfo_VERSION 23.11.04@cpuinfo_VERSION %version@' CMakeLists.txt
# FIXME
%__subst 's@Version: @Version: %version@' libcpuinfo.pc.in

# Our version of gtest requires c++17
%__subst 's@CXX_STANDARD\s\+14@CXX_STANDARD 17@' CMakeLists.txt

# The following test may fail, depending on the build machine CPU. Let's skip it.
%__subst 's@known_uarch@DISABLED_known_uarch@g' test/init.cc

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DUSE_SYSTEM_GOOGLETEST=ON \
    -DCPUINFO_LIBRARY_TYPE=shared \
    -DCPUINFO_RUNTIME_TYPE=shared \
%if_with check
    -DCPUINFO_BUILD_UNIT_TESTS=ON \
%else
    -DCPUINFO_BUILD_UNIT_TESTS=OFF \
%endif
    -DCPUINFO_BUILD_MOCK_TESTS=OFF \
    -DCPUINFO_BUILD_BENCHMARKS=OFF

%cmake_build

%install
%cmake_install

%check
%if_with check
%ctest
%endif

%files
%_bindir/isa-info
%_bindir/cpu-info
%_bindir/cache-info
%ifarch x86_64
%_bindir/cpuid-dump
%endif

%files -n libcpuinfo%soversion
%_libdir/libcpuinfo.so.%soversion

%files -n libcpuinfo-devel
%doc LICENSE
%doc README.md
%_includedir/cpuinfo.h
%dir %_datadir/cpuinfo/
%_datadir/cpuinfo/cpuinfo-*.cmake
%_libdir/libcpuinfo*.so
%_pkgconfigdir/libcpuinfo.pc

%changelog
* Tue Dec 15 2026 Ivan A. Melnikov <iv@altlinux.org> 25.11.14-alt2
- import loongarch64 support from upstream PR
  (https://github.com/pytorch/cpuinfo/pull/273)
- fix and enable %%check on x86_64

* Mon Jun 22 2026 Nikita Shmatko <nash@altlinux.org> 25.11.14-alt1
- new version (25.11.14)
- added ABI versioning

* Mon Mar 10 2025 Vitaly Lipatov <lav@altlinux.ru> 25.02.19-alt1
- new version (25.02.19) with rpmgs script
- build for all arches

* Mon Mar 10 2025 Vitaly Lipatov <lav@altlinux.ru> 24.09.26-alt1
- initial build for ALT Sisyphus
