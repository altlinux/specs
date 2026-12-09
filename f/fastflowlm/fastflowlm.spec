Name: fastflowlm
Version: 1.0.15
Release: alt1

Summary: Local inference CLI for AMD XDNA NPUs
License: MIT and MIT-0 and Apache-2.0 and BSL-1.0 and BSD-2-Clause and BSD-3-Clause and Unicode-3.0 and Unicode-DFS-2016 and Proprietary
Group: Sciences/Computer science
Url: https://github.com/ROCm/FastFlowLM
Vcs: https://github.com/ROCm/FastFlowLM.git

ExclusiveArch: x86_64

Source: %name-%version.tar
Patch0: %name-%version-submodules.patch
Patch1: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake ninja-build gcc-c++ rust patchelf pkg-config
BuildRequires: libxrt-devel
BuildRequires: boost-devel-headers boost-program_options-devel
BuildRequires: boost-beast-devel boost-asio-devel
BuildRequires: libcurl-devel libedit-devel libjpeg-devel libwebp-devel libdrm-devel libgomp-devel
BuildRequires: libopus-devel libogg-devel libvorbis-devel
Requires: xrt-plugin-amdxdna

%add_debuginfo_skiplist %_libdir/fastflowlm
# Engine .so are prebuilt and carry no debug info (skiplist above), so the
# auto-generated debuginfo requires on their .debug pairs cannot be satisfied.
%filter_from_requires /^\/usr\/lib\/debug\/usr\/lib64\/fastflowlm\//d

%description
FastFlowLM command-line inference runner for AMD XDNA NPUs. The CLI source
is MIT-licensed; the precompiled NPU engine libraries and .xclbin files are
covered by LICENSE_BINARY.txt (FastFlowLM NPU Binary License), which permits
use, copy and redistribution of unmodified binaries together with that
license. The XRT runtime and AMD XDNA plugin are provided by separate
system packages.

%prep
%setup
%autopatch -p1

%build
cd src
export CARGO_NET_OFFLINE=true
%cmake -GNinja \
    -DCMAKE_INSTALL_LIBDIR=lib64 \
    -DCMAKE_SKIP_INSTALL_RPATH:BOOL=OFF \
    -DFLM_ALT_PACKAGE=ON \
    -DFLM_USE_HRX=OFF \
    -DFLM_PORTABLE_BUILD=OFF \
    -DFLM_VERSION=1.0.15 \
    -DNPU_VERSION=32.0.203.304
%cmake_build

%install
cd src
%cmake_install
cd ..
find third_party/tokenizers-cpp third_party/xgrammar src/include/pocketfft src/include/dr_libs src/include/lodepng -type f \( \
    -name 'LICENSE*' -o -name 'COPYING*' -o -name 'NOTICE*' -o \
    -name 'COPYRIGHT*' -o -name 'AUTHORS*' -o -name 'UNLICENSE*' \) -print |
while IFS= read -r license; do
    install -D -m644 "$license" \
        "%buildroot%_docdir/%name-%version/licenses/$license"
done
# README installed manually: a relative %%doc entry makes rpm recreate the
# whole %%_docdir at %%files time, which would wipe the licenses tree above.
install -D -m644 README.md "%buildroot%_docdir/%name-%version/README.md"

%files
%dir %_docdir/%name-%version
%_docdir/%name-%version/README.md
%_docdir/%name-%version/licenses/
%_bindir/flm
%dir %_libdir/fastflowlm
%_libdir/fastflowlm/*.so
%_includedir/AutoModel/
%dir %_libdir/cmake/FastFlowLMModelExtension
%_libdir/cmake/FastFlowLMModelExtension/*.cmake
%dir %_datadir/flm
%_datadir/flm/LICENSE_RUNTIME.txt
%_datadir/flm/LICENSE_BINARY.txt
%_datadir/flm/THIRD_PARTY_NOTICES.txt
%_datadir/flm/model_list.json
%_datadir/flm/model_info.json
%_datadir/flm/schemas/
%_datadir/flm/xclbins/

%changelog
* Tue Dec 08 2026 Semen Fomchenkov <armatik@altlinux.org> 1.0.15-alt1
- New upstream release 1.0.15.

* Wed Oct 21 2026 Semen Fomchenkov <armatik@altlinux.org> 1.0.6-alt0.1.git77f97ae
- Initial build for ALT Sisyphus.
