Name: ladybird
Version: 2026.52.1
Release: alt1

Summary: A truly independent web browser
License: BSD-2-Clause
Group: Networking/WWW
URL: https://ladybird.org/
VCS: https://github.com/LadybirdBrowser/ladybird

ExclusiveArch: aarch64 x86_64

Source0: %name-%version.tar
Source1: crates.tar
Source2: assets-%version.tar

BuildRequires(pre): rpm-build-cmake
BuildRequires: /proc
BuildRequires: cmake ninja-build gcc-c++
BuildRequires: rust-cargo git-core
BuildRequires: glslang

BuildRequires: pkgconfig(libedit)
BuildRequires: pkgconfig(mimalloc)
BuildRequires: cmake(cpptrace)
BuildRequires: cmake(FastFloat)
BuildRequires: cmake(simdutf)
BuildRequires: cmake(zmij)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libavif)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(wuffs)
BuildRequires: pkgconfig(libyuv)
BuildRequires: pkgconfig(libavcodec) pkgconfig(libavutil) pkgconfig(libswresample)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: cmake(VulkanHeaders)
BuildRequires: pkgconfig(vulkan) pkgconfig(gl)
BuildRequires: cmake(VulkanMemoryAllocator)
BuildRequires: pkgconfig(libva) pkgconfig(libva-drm)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(icu-i18n) >= 78.3
BuildRequires: pkgconfig(openssl)
BuildRequires: cmake(SDL3)
BuildRequires: pkgconfig(simdjson)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libpsl)
BuildRequires: pkgconfig(angle)
BuildRequires: pkgconfig(skia) >= 148
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gio-2.0) pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(wayland-client) pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(libpulse)
BuildRequires: cmake(Qt6Core) cmake(Qt6Gui) cmake(Qt6Widgets) cmake(Qt6DBus)
BuildRequires: cmake(Qt6Positioning)

# The bundled FFmpeg is loaded with dlopen() at runtime, so it is not linked.
Requires: libavcodec63 libswresample7
Requires: ca-certificates
Requires: font(liberationsans)

%description
Ladybird is a truly independent web browser, using a novel engine
based on web standards.
Ladybird uses a multi-process architecture with a main UI process,
several WebContent renderer processes, an ImageDecoder process,
and a RequestServer process.
Image decoding and network connections are done out of process
to be more robust against malicious content.
Each tab has its own renderer process, which is sandboxed from
the rest of the system.

%prep
%setup -a1 -a2

%conf
%ifdef bootstrap
cargo vendor --locked --versioned-dirs vendor
tar cf %SOURCE1 .cargo vendor
# Assets the build downloads: PDF.js (patched for Ladybird) is fetched here
# explicitly, the rest (HSTS preload list, Noto emoji font, FFmpeg headers
# of the other libavcodec majors) is downloaded by the CMake configure run.
mkdir -p cache/pdfjs
python3 - << 'PY'
import urllib.request, zipfile
archive = 'cache/pdfjs-6.5.438-dist.zip'
urllib.request.urlretrieve(
    'https://github.com/mozilla/pdf.js/releases/download/v6.5.438/pdfjs-6.5.438-dist.zip',
    archive)
zipfile.ZipFile(archive).extractall('cache/pdfjs')
PY
patch -p1 -d cache/pdfjs < Meta/CMake/vcpkg/overlay-ports/pdfjs/0001-ladybird-embed.patch
%cmake \
	-G Ninja \
	-DCMAKE_BUILD_TYPE=Release \
	-DENABLE_NETWORK_DOWNLOADS=ON \
	-DLADYBIRD_CACHE_DIR=$PWD/cache \
	-DPDFJS_DIR=$PWD/cache/pdfjs \
	-DBUILD_TESTING=OFF \
	-DENABLE_INSTALL_HEADERS=OFF \
	-DLADYBIRD_ENABLE_UPDATE_CHECK=OFF \
	-DLADYBIRD_BASELINE_CPU_TARGET=ON
tar cf %SOURCE2 cache
%endif

%build
export CARGO_NET_OFFLINE=true
%cmake \
	-G Ninja \
	-DCMAKE_BUILD_TYPE=Release \
	-DENABLE_NETWORK_DOWNLOADS=OFF \
	-DLADYBIRD_CACHE_DIR=$PWD/cache \
	-DPDFJS_DIR=$PWD/cache/pdfjs \
	-DBUILD_TESTING=OFF \
	-DENABLE_INSTALL_HEADERS=OFF \
	-DLADYBIRD_ENABLE_UPDATE_CHECK=OFF \
	-DLADYBIRD_BASELINE_CPU_TARGET=ON
%cmake_build

%install
%cmake_install
rm -rf %buildroot%_datadir/Ladybird \
	%buildroot%_datadir/Lagom/*.cmake \
	%buildroot%_prefix/COMMIT \
	%buildroot%_libdir/liblagom-*.so \
	%buildroot%_libdir/liblagom-*.a
mv %buildroot%_bindir/js %buildroot%_bindir/ladybird-js
mv %buildroot%_bindir/wasm %buildroot%_bindir/ladybird-wasm

%files
%doc README.md LICENSE
%_bindir/ladybird
%_bindir/ladybird-driver
%_bindir/ladybird-js
%_bindir/ladybird-wasm
/usr/libexec/ladybird-*
%_libdir/liblagom-*.so.*
%_datadir/Lagom
%_datadir/applications/org.ladybird.Ladybird.desktop
%_datadir/dbus-1/services/org.ladybird.Ladybird.service
%_datadir/icons/hicolor/scalable/apps/org.ladybird.Ladybird.svg
%_datadir/metainfo/org.ladybird.Ladybird.metainfo.xml

%changelog
* Wed Dec 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.52.1-alt1
- 2026.52.1 released

* Tue Nov 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.47.7-alt1
- initial build
