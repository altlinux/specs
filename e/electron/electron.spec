%define _unpackaged_files_terminate_build 1
%def_with check

# Build-time tools (e.g. v8_context_snapshot_generator) need $ORIGIN RPATHs
# preserved. Same setting as ALT chromium spec.
%set_verify_elf_method rpath=relaxed textrel=relaxed lfs=relaxed lint=relaxed

%define electron_outdir out/Release
%define electron_sandbox %_libdir/electron/chrome-sandbox

# Bundled Chromium clang (currently 23) is ahead of what ALT ships, so pin
# to the matching packaged toolchain.
%define llvm_version 22.1
%define llvm_major   22

Name: electron
Version: 45.3.3
Release: alt1

Summary: Build cross-platform desktop apps with JavaScript, HTML, and CSS
License: MIT
Group: Development/Other
Url: https://electronjs.org/
VCS: https://github.com/electron/electron.git
ExclusiveArch: %electron_arches

Source0: %name-%version.tar.zst
Source1: chromium.tar.zst
Source2: chromium-third-party.tar.zst
Source3: electron-node-modules.tar.zst
Source4: %name-%version-alt.patch
Source5: %name-sandbox.control
### Start Patches
Patch1: 0001-electron-45.3.3-alt-gn-root.patch
Patch2: 0002-vendor-swiftshader-Use-bundled-llvm-16-and-fix-STL-i.patch
Patch3: 0003-vendor-chromium-Point-bindgen-at-system-libclang-und.patch
Patch4: 0004-electron-45.3.3-alt-clang-flags.patch
Patch5: 0005-electron-45.3.3-alt-clang-libdir.patch
Patch6: 0006-electron-45.3.3-alt-node-version-check.patch
Patch7: 0007-electron-45.3.3-alt-chromium-libcxx22-missing-includes.patch
Patch8: 0008-vendor-chromium-Revert-ParseRequestCookieLine-to-con.patch
Patch9: 0009-electron-45.3.3-alt-chromium-optional-value-or-types.patch
Patch10: 0010-vendor-pthreadpool-Block-clang-22-stdatomic.h-via-__.patch
Patch11: 0011-vendor-mojo-Neutralize-vector-bool-static_assert-in-.patch
Patch12: 0012-vendor-chromium-Add-absolute-RPATH-from-CHROMIUM_RPA.patch
Patch13: 0013-vendor-chromium-Avoid-std-find-prvalue-in-private_ke.patch
Patch14: 0014-vendor-chromium-Force-use_safe_libcxx-for-the-V8-san.patch
Patch15: 0015-vendor-chromium-Replace-std-ranges-iota-with-std-iot.patch
Patch16: 0016-vendor-chromium-Drop-bytemuck-core-simd-LaneCount-bo.patch
Patch17: 0017-vendor-chromium-Gate-V8_USE-sanitizer-macros-on-GN.patch
Patch18: 0018-vendor-chromium-Use-glibc-SYS_SECCOMP-enum-drop-coll.patch
Patch19: 0019-vendor-chromium-Avoid-std-map-find-with-raw_ref-key-.patch
Patch20: 0020-electron-45.3.3-alt-debian-system-rust-crubit.patch
Patch21: 0021-electron-45.3.3-alt-debian-rust-stdlib-libs.patch
Patch22: 0022-electron-45.3.3-alt-debian-private-verification-tokens.patch
Patch23: 0023-electron-45.3.3-alt-dawn-system-go.patch
Patch24: 0024-electron-45.3.3-alt-v8-metagen-unbundle-flags.patch
Patch25: 0025-electron-45.3.3-alt-opensuse-optional-value-or.patch
Patch26: 0026-electron-45.3.3-alt-resource-allowlist-depfile.patch
Patch27: 0027-electron-45.3.3-alt-sandbox-control.patch
### End Patches

# Loaded via dlopen, invisible to autoreq.
Requires: libvulkan1

BuildRequires(pre): control
BuildRequires(pre): rpm-macros-electron
BuildRequires(pre): rpm-build-licenses
BuildRequires(pre): rpm-build-ninja
BuildRequires: /proc

# Toolchain
BuildRequires: clang%llvm_version
BuildRequires: clang%llvm_version-devel
BuildRequires: lld%llvm_version
BuildRequires: llvm%llvm_version-devel
BuildRequires: clang%llvm_version-support
BuildRequires: libclang%llvm_major
# Chromium 148 requires at least this GN revision.
BuildRequires: gn >= 0.2384.1740f5c2
BuildRequires: esbuild
BuildRequires: typescript-go-noembed
# Chromium build scripts require Node.js 22.18.0 or newer.
BuildRequires: nodejs >= 22.18.0
BuildRequires: npm
BuildRequires: rust
BuildRequires: rust-bindgen
BuildRequires: rustfmt
BuildRequires: golang
# Replaces chromium-bundled libc++; same as ALT chromium spec.
BuildRequires: libcxx-devel
BuildRequires: libcxx-static
BuildRequires: libcxxabi-devel
BuildRequires: libcxxabi-static

# Code generators / build-time tools (chromium codegen, post-build cleanup)
BuildRequires: bison
BuildRequires: flex
BuildRequires: gperf
BuildRequires: glibc-kernheaders
BuildRequires: chrpath
BuildRequires: elfutils
BuildRequires: patchutils
BuildRequires: xdg-utils

# Python modules used by mojo / blink / devtools build scripts
BuildRequires: python3(bs4)
BuildRequires: python3(html5lib)
BuildRequires: python3(markupsafe)
BuildRequires: python3(ply)
BuildRequires: python3(simplejson)

# GTK / GNOME stack
BuildRequires: libgtk+3-devel
BuildRequires: libgdk-pixbuf-devel
BuildRequires: libat-spi2-core-devel
BuildRequires: at-spi2-atk-devel
BuildRequires: libsecret-devel

# System libraries Chromium links against (not bundled in our config)
BuildRequires: libgio-devel
BuildRequires: libcups-devel
BuildRequires: libnss-devel
BuildRequires: libnspr-devel
BuildRequires: libdbus-devel
BuildRequires: libalsa-devel
BuildRequires: libpulseaudio-devel
BuildRequires: libpci-devel
BuildRequires: libcap-devel
BuildRequires: libudev-devel
BuildRequires: libuuid-devel
BuildRequires: libcurl-devel
BuildRequires: libkrb5-devel
BuildRequires: libffi-devel
BuildRequires: libexpat-devel
BuildRequires: libnotify-devel
BuildRequires: pipewire-libs-devel

# Fonts / text
BuildRequires: fontconfig-devel
BuildRequires: libfreetype-devel
BuildRequires: libharfbuzz-devel

# Graphics / GPU
BuildRequires: libGL-devel
BuildRequires: libgbm-devel
BuildRequires: libva-devel
BuildRequires: libdrm-devel

# X11
BuildRequires: libX11-devel
BuildRequires: libxcb-devel
BuildRequires: libxkbcommon-devel
BuildRequires: libxshmfence-devel
BuildRequires: libXcomposite-devel
BuildRequires: libXcursor-devel
BuildRequires: libXdamage-devel
BuildRequires: libXext-devel
BuildRequires: libXfixes-devel
BuildRequires: libXi-devel
BuildRequires: libXrandr-devel
BuildRequires: libXrender-devel
BuildRequires: libXScrnSaver-devel
BuildRequires: libXtst-devel

%if_with check
BuildRequires: xvfb-run
%endif

%description
Electron is a framework for building cross-platform desktop applications
with web technologies (JavaScript, HTML and CSS). It bundles the Chromium
rendering engine and the Node.js runtime into a single executable, so the
same code base runs on Linux, macOS and Windows.

This package provides the Electron runtime, command-line launcher and the
bundled resources. It is intended both as a dependency for Electron
applications and as a development tool for building and packaging them.

On systems that block unprivileged user namespaces, an administrator can
enable the setuid sandbox with "control electron-sandbox public".
Use "control electron-sandbox restricted" to restore the default.

%prep
%setup -c -T
mkdir -p src/electron
tar -xf %SOURCE0 -C src/electron --strip-components=1
tar -xf %SOURCE1 -C src --strip-components=1
mkdir -p src/third_party
tar -xf %SOURCE2 -C src/third_party --strip-components=1

patch -p1 -d src/electron < %SOURCE4

# The cumulative Electron patch uses a different source root.
# Apply all declared Chromium patches from the vendor root.
pushd src
%autopatch -p1
sed -i 's|@ELECTRON_SANDBOX@|%electron_sandbox|g' sandbox/linux/suid/client/setuid_sandbox_host.cc
popd

tar -xf %SOURCE3 -C src/electron
test -x src/electron/node_modules/.bin/tsc

# ELECTRON_PATCH_NO_GIT switches the script from `git am` to GNU `patch`
# so we don't need a git tree inside the build root.
ELECTRON_PATCH_NO_GIT=1 \
    python3 src/electron/script/apply_all_patches.py \
        src/electron/patches/config.json

# Synthesize lastchange.py outputs: vendor is a bare tarball with no .git.
TS="${SOURCE_DATE_EPOCH:-$(date +%s)}"
mkdir -p src/build/util
printf '%s' "$TS" > src/build/util/LASTCHANGE.committime
printf 'LASTCHANGE=%040d-refs/heads/main@{#0}\nLASTCHANGE_YEAR=%s\n' \
    0 "$(date -u -d @$TS +%Y)" > src/build/util/LASTCHANGE

mkdir -p src/gpu/config src/skia/ext src/gpu/webgpu
printf '#define GPU_LISTS_VERSION "0"\n' > src/gpu/config/gpu_lists_version.h
printf '#define SKIA_COMMIT_HASH "0"\n'  > src/skia/ext/skia_commit_hash.h
printf '#define DAWN_COMMIT_HASH "0"\n'  > src/gpu/webgpu/dawn_commit_hash.h

# WebUI build expects a bundled node at this path; vendor doesn't ship it.
mkdir -p src/third_party/node/linux/node-linux-x64/bin
ln -sf /usr/bin/node src/third_party/node/linux/node-linux-x64/bin/node

# The native compiler reads Chromium's patched declarations beside its executable.
install -m755 %_prefix/libexec/typescript-go/tsgo-noembed src/third_party/typescript/linux-amd64/src/lib/tsc

# Vendor ships only an x86_64 esbuild binary (fails to exec on aarch64).
# esbuild refuses to run if host npm version != binary version, so rewrite
# the pin to the system package version. Same approach as ALT chromium.
# Bump %es_old when vendor is regenerated.
%define es_old "0\.28\.2"
%define es_new %(rpmquery --qf '%%{VERSION}' esbuild)
sed -i 's!%es_old!"%es_new"!g' \
    `grep -Rl \"%es_old\" src/third_party/devtools-frontend/src`
mkdir -p src/third_party/devtools-frontend/src/third_party/esbuild
ln -sf %_bindir/esbuild \
    src/third_party/devtools-frontend/src/third_party/esbuild/esbuild

test -f src/electron/build/args/release.gn
test -f src/.gn
test -d src/third_party/blink || test -d src/third_party/icu

%build
export PATH="%_bindir:$PATH"
cd src

export ALTWRAP_LLVM_VERSION="%llvm_version"

# Consumed by the patched rpath_for_built_shared_libraries config:
# $ORIGIN for build-time tools, absolute path once installed.
export CHROMIUM_RPATH="%_libdir/electron"

# A non-empty rust_sysroot_absolute flips use_chromium_rust_toolchain=false
# in build/config/rust.gni and skips the read_file() on the pruned
# third_party/rust-toolchain/VERSION.
RUST_SYSROOT="$(rustc --print sysroot)"
# Cache-busting key only; must be a single token because the rsp file is
# split on spaces.
RUSTC_VERSION="$(rustc --version | tr -d '()' | tr -s ' ' '-')"

CLANG_RESOURCE_DIR="$(/usr/bin/clang-%llvm_major -print-resource-dir)"
CLANG_VERSION="$(basename "$CLANG_RESOURCE_DIR")"

# ALT keeps compiler-rt under lib64/clang/<v>/lib (multilib); chromium GN
# hardcodes lib/clang/<v>/lib. Same workaround as ALT chromium's
# 0025-Fix-rust-clang-path.patch.
export CLANG_LIBDIR="$CLANG_RESOURCE_DIR/lib"

# Chromium's standard toolchain templates ignore CFLAGS/CXXFLAGS/LDFLAGS,
# so -stdlib=libc++ never reaches cc invocations and clang silently picks
# up libstdc++ headers; TU-wide ABI mismatch ("no viable conversion from
# 'const_iterator' ..." in net/cookies/cookie_util.cc). The unbundle:default
# toolchain honors $CC/$CXX/$AR/$CFLAGS/$CXXFLAGS/$LDFLAGS. Same as ALT
# chromium spec.
export CC="clang"
export CXX="clang++"
export AR="llvm-ar"
export NM="llvm-nm"
export RANLIB="llvm-ranlib"
export CXXFLAGS="${CXXFLAGS:-} -stdlib=libc++ -I/usr/include/c++/v1"
export LDFLAGS="${LDFLAGS:-} -stdlib=libc++ -L%_libdir -lc++ -lc++abi"

# Chromium passes unstable -Z flags to rustc; only accepted on stable
# rustc with this flag.
export RUSTC_BOOTSTRAP=1

# Tint's Go source generator uses only local packages and the standard library.
# Keep the source-only build offline and use the packaged Go toolchain.
export GOPROXY=off
export GOSUMDB=off
export GOTOOLCHAIN=local

gn_arg=()
gn_arg+=( import\(\"//electron/build/args/release.gn\"\) )

# Toolchain
gn_arg+=( custom_toolchain=\"//build/toolchain/linux/unbundle:default\" )
gn_arg+=( host_toolchain=\"//build/toolchain/linux/unbundle:default\" )
gn_arg+=( clang_base_path=\"/usr/lib/llvm-%llvm_version\" )
gn_arg+=( clang_use_chrome_plugins=false )
gn_arg+=( clang_version=\"$CLANG_VERSION\" )

# The bundled libclang is an x86_64 ELF. Run V8 metagen with the host
# toolchain's libclang and the Python bindings from the Chromium sources.
gn_arg+=( v8_metagen_libclang_so=\"/usr/lib/llvm-%llvm_version/%_lib/libclang.so\" )
gn_arg+=( v8_metagen_libclang_bindings_dir=\"$PWD/third_party/llvm-libclang/bindings/python\" )

# Libc++ / sysroot
gn_arg+=( is_component_build=false )
gn_arg+=( use_sysroot=false )
gn_arg+=( use_custom_libcxx=false )

# System libraries
gn_arg+=( use_system_libffi=true )
gn_arg+=( use_system_vulkan_headers=true )

# Rust
gn_arg+=( rust_sysroot_absolute=\"$RUST_SYSROOT\" )
gn_arg+=( rustc_version=\"$RUSTC_VERSION\" )
gn_arg+=( rust_bindgen_root=\"/usr\" )

# System rustc and LLD use different LLVM versions, so Rust must emit
# native objects instead of bitcode for cross-language ThinLTO.
gn_arg+=( toolchain_supports_rust_thin_lto=false )

# Debug / warnings
gn_arg+=( treat_warnings_as_errors=false )
gn_arg+=( symbol_level=0 )
gn_arg+=( blink_symbol_level=0 )
gn_arg+=( v8_symbol_level=0 )
gn_arg+=( chrome_pgo_phase=0 )
# release.gn points v8_builtins_profiling_log_file at the Electron-generated
# V8 builtins profile, which is downloaded by gclient hooks and is absent
# from the vendored tree. v8/BUILD.gn adds it as a mksnapshot source whenever
# the path is non-empty (independent of chrome_pgo_phase), so ninja aborts:
# "electron-v8-builtins.profile missing and no known rule to make it". Clear
# it to build V8 without builtins PGO (C++ PGO is already off above).
gn_arg+=( v8_builtins_profiling_log_file=\"\" )

# Electron
gn_arg+=( override_electron_version=\"%version\" )

# ThinLTO adds ~1.5-2x per-file compile time on heavy blink/content TUs
# (measured via -ftime-report, task 417157 build/41), and aarch64 hits
# the 8h girar wall-clock limit before reaching the link step where the
# devirtualization payoff lives (build/44: 39064/45758 targets in 8h).
# x86_64 builds in ~1h and keeps ThinLTO. Mirrors chromium22.spec:511-516.
%ifarch aarch64
gn_arg+=( use_thin_lto=false )
gn_arg+=( thin_lto_enable_optimizations=false )
%endif

# build/toolchain/gcc_toolchain.gni hardcodes
# //third_party/rust-toolchain/bin/rustc as a rustc_wrapper input,
# independent of rust_sysroot_absolute (which only redirects the rustc
# actually invoked). The bundled toolchain is pruned from the vendor tree,
# so ninja aborts: "rustc missing and no known rule to make it". Point the
# expected paths at the system rust binaries. Same as ALT chromium spec.
mkdir -p third_party/rust-toolchain/bin
ln -sf %_bindir/rustc third_party/rust-toolchain/bin/rustc
ln -sf %_bindir/rustfmt third_party/rust-toolchain/bin/rustfmt
ln -sf %_bindir/bindgen third_party/rust-toolchain/bin/bindgen

# blink codegen runs a prebuilt CIPD gperf (third_party/gperf/cipd/bin/gperf)
# that is an x86_64 ELF, so it fails with "Exec format error" on aarch64.
# Replace it with the system gperf. Same as ALT chromium spec.
ln -sf %_bindir/gperf third_party/gperf/cipd/bin/gperf

gn gen %electron_outdir --args="${gn_arg[*]}"

# %ninja_build expands to -j$NPROCS (-j32 on the aarch64 builder). llvm-22 needs
# ~2.5 GB RAM per heavy content/browser TU, so at -j32 the builder swaps and the
# second half crawls (8 min/file), missing the 8h girar wall. ThinLTO on
# (build/44) and off (build/110) both died at ~39000/45700 targets in 8h, so the
# wall is memory thrash, not LTO. Cap jobs on aarch64 like chromium22.spec.
%ifarch aarch64
%_bindir/ninja -j24 -C %electron_outdir electron
%else
%ninja_build -C %electron_outdir electron
%endif

%install
mkdir -p %buildroot%_libdir/electron
mkdir -p %buildroot%_bindir

install -m 0755 src/%electron_outdir/electron %buildroot%_libdir/electron/electron

cp -a src/%electron_outdir/{resources,locales,angledata,hyphen-data} \
    %buildroot%_libdir/electron/
cp -a src/%electron_outdir/{*.pak,*.bin,*.dat} %buildroot%_libdir/electron/

# Skip libVkICD_mock_icd.so (tests-only) and libvulkan.so.1 (system).
cp -a src/%electron_outdir/{libEGL,libGLESv2,libffmpeg,libvk_swiftshader}.so \
    %buildroot%_libdir/electron/
install -m 0644 src/%electron_outdir/vk_swiftshader_icd.json \
    %buildroot%_libdir/electron/

install -m 0755 src/%electron_outdir/chrome_crashpad_handler \
    %buildroot%_libdir/electron/chrome_crashpad_handler

# Chromium prefers user namespaces. Keep the setuid fallback opt-in.
install -m 0700 src/%electron_outdir/chrome_sandbox %buildroot%electron_sandbox
install -Dpm755 %SOURCE5 %buildroot%_controldir/electron-sandbox
subst -p 's|@ELECTRON_SANDBOX@|%electron_sandbox|g' %buildroot%_controldir/electron-sandbox

ln -s -r %buildroot%_libdir/electron/electron %buildroot%_bindir/electron

%check
facility=%buildroot%_controldir/electron-sandbox
test "$(stat -c %%a %buildroot%electron_sandbox)" = 700
test "$("$facility" list)" = "restricted public"
grep -Fq '%electron_sandbox' "$facility"

cd src
EBIN="%electron_outdir/electron"
# The production binary has an absolute RPATH (%_libdir/electron) baked in
# for the installed layout, so in the build tree it can't find its
# sibling .so's (libffmpeg, libGLESv2, libvk_swiftshader, ...).
export LD_LIBRARY_PATH="$PWD/%electron_outdir"

# 1. --version reports the version we built. --no-sandbox because
#    even --version goes through content_main and brings up the
#    zygote, which needs unprivileged userns (absent in hasher).
$EBIN --no-sandbox --version | grep -F "%version"

# 2. Node embedding: ELECTRON_RUN_AS_NODE loads and exposes electron +
#    chrome + node runtime versions.
ELECTRON_RUN_AS_NODE=1 $EBIN -e '
  const v = process.versions;
  if (!v.electron || !v.chrome || !v.node)
      throw new Error("missing versions: " + JSON.stringify(v));
  console.log("versions:", v.electron, v.chrome, v.node);
'

# 3. Headless GUI lifecycle: real Electron app reaches `ready` and quits
#    cleanly. --no-sandbox because hasher chroot has no unprivileged
#    userns; xvfb-run supplies a fake display.
mkdir -p smoke-app
cat > smoke-app/package.json <<'EOF'
{ "name": "smoke", "main": "main.js" }
EOF
cat > smoke-app/main.js <<'EOF'
const { app } = require('electron');
app.whenReady().then(() => { console.log('ready'); app.quit(); });
EOF
xvfb-run -a $EBIN --no-sandbox smoke-app

%pre
# Older packages shipped the helper setuid without a control facility.
if [ -x %_controldir/electron-sandbox ]; then
    %pre_control electron-sandbox
else
    rm -f %_runtimedir/control/electron-sandbox
fi

%post
if [ "$1" -eq 1 ] || [ -s %_runtimedir/control/electron-sandbox ]; then
    %post_control -s restricted electron-sandbox
fi

%files
%doc src/electron/README.md src/electron/LICENSE
%config %_controldir/electron-sandbox
%_bindir/electron
%dir %_libdir/electron
%verify(not mode) %attr(0700,root,root) %electron_sandbox
%_libdir/electron/electron
%_libdir/electron/chrome_crashpad_handler
%_libdir/electron/*.so
%_libdir/electron/*.pak
%_libdir/electron/*.bin
%_libdir/electron/*.dat
%_libdir/electron/vk_swiftshader_icd.json
%_libdir/electron/angledata/
%_libdir/electron/hyphen-data/
%_libdir/electron/locales/
%_libdir/electron/resources/

%changelog
* Tue Dec 22 2026 Grant Makyan <karonus@altlinux.org> 45.3.3-alt1
- New version.
- Use the shared list of supported architectures (Closes: 61736).
- Disable setuid on chrome-sandbox by default (Closes: 61948).
- Fixes:
  + CVE-2026-10881: Out of bounds read and write in ANGLE.
  + CVE-2026-10882: Use after free in Network.
  + CVE-2026-10883: Out of bounds write in ANGLE.
  + CVE-2026-10884: Use after free in Chromecast.
  + CVE-2026-10885: Use after free in Chrome for iOS.
  + CVE-2026-10886: Use after free in FileSystem.
  + CVE-2026-10887: Use after free in Chromoting.
  + CVE-2026-10888: Use after free in Cast Streaming.
  + CVE-2026-10889: Out of bounds read in ANGLE.
  + CVE-2026-10890: Use after free in Cast.
  + CVE-2026-10891: Use after free in GFX.
  + CVE-2026-10892: Out of bounds write in GPU.
  + CVE-2026-10893: Use after free in Chromoting.
  + CVE-2026-10894: Use after free in Printing.
  + CVE-2026-10895: Use after free in Ozone.
  + CVE-2026-10896: Use after free in Chrome for iOS.
  + CVE-2026-10897: Out of bounds write in GPU.
  + CVE-2026-10898: Stack buffer overflow in GPU.
  + CVE-2026-10899: Use after free in Ozone.
  + CVE-2026-10900: Use after free in Passwords.
  + CVE-2026-10901: Use after free in Passwords.
  + CVE-2026-10902: Use after free in Ozone.
  + CVE-2026-10903: Use after free in WebRTC.
  + CVE-2026-10904: Inappropriate implementation in V8.
  + CVE-2026-10905: Use after free in Network.
  + CVE-2026-10906: Use after free in WebAuthentication.
  + CVE-2026-10907: Out of bounds write in ANGLE.
  + CVE-2026-10908: Use after free in FullScreen.
  + CVE-2026-10909: Use after free in Dawn.
  + CVE-2026-10910: Type Confusion in V8.
  + CVE-2026-10911: Insufficient validation of untrusted input in Media.
  + CVE-2026-10912: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-10913: Use after free in ANGLE.
  + CVE-2026-10914: Use after free in ANGLE.
  + CVE-2026-10915: Use after free in Core.
  + CVE-2026-10916: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-10917: Insufficient validation of untrusted input in Media.
  + CVE-2026-10918: Use after free in Viz.
  + CVE-2026-10919: Use after free in ANGLE.
  + CVE-2026-10920: Insufficient validation of untrusted input in WebShare.
  + CVE-2026-10921: Integer overflow in Dawn.
  + CVE-2026-10922: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-10923: Use after free in WebAppInstalls.
  + CVE-2026-10924: Integer overflow in Chromecast.
  + CVE-2026-10925: Out of bounds write in Skia.
  + CVE-2026-10926: Use after free in Cast.
  + CVE-2026-10927: Out of bounds read in Dawn.
  + CVE-2026-10928: Script injection in Headless.
  + CVE-2026-10929: Heap buffer overflow in ANGLE.
  + CVE-2026-10930: Out of bounds read in ANGLE.
  + CVE-2026-10931: Use after free in FileSystem.
  + CVE-2026-10932: Use after free in UI.
  + CVE-2026-10933: Use after free in Audio.
  + CVE-2026-10934: Use after free in Autofill.
  + CVE-2026-10935: Inappropriate implementation in V8.
  + CVE-2026-10936: Type Confusion in V8.
  + CVE-2026-10937: Inappropriate implementation in Passwords.
  + CVE-2026-10938: Insufficient validation of untrusted input in Input.
  + CVE-2026-10939: Use after free in WebRTC.
  + CVE-2026-10940: Race in Codecs.
  + CVE-2026-10941: Out of bounds memory access in Skia.
  + CVE-2026-10942: Insufficient validation of untrusted input in UI.
  + CVE-2026-10943: Use after free in WebRTC.
  + CVE-2026-10944: Insufficient policy enforcement in Autofill.
  + CVE-2026-10945: Use after free in PDF.
  + CVE-2026-10946: Heap buffer overflow in Media.
  + CVE-2026-10947: Use after free in WebRTC.
  + CVE-2026-10948: Use after free in WebRTC.
  + CVE-2026-10949: Heap buffer overflow in Video.
  + CVE-2026-10950: Insufficient policy enforcement in Autofill.
  + CVE-2026-10951: Use after free in Autofill.
  + CVE-2026-10952: Use after free in Chrome for iOS.
  + CVE-2026-10953: Use after free in Core.
  + CVE-2026-10954: Use after free in Actor.
  + CVE-2026-10955: Type Confusion in ANGLE.
  + CVE-2026-10956: Use after free in MimeHandlerView.
  + CVE-2026-10957: Use after free in Glic.
  + CVE-2026-10958: Use after free in Chrome for iOS.
  + CVE-2026-10959: Use after free in Input.
  + CVE-2026-10960: Uninitialized Use in Codecs.
  + CVE-2026-10961: Use after free in Chrome for iOS.
  + CVE-2026-10962: Type Confusion in Media.
  + CVE-2026-10963: Integer overflow in V8.
  + CVE-2026-10964: Integer overflow in V8.
  + CVE-2026-10965: Integer overflow in DevTools.
  + CVE-2026-10966: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-10967: Use after free in SurfaceCapture.
  + CVE-2026-10968: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-10969: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-10970: Insufficient validation
    of untrusted input in InterestGroups.
  + CVE-2026-10971: Insufficient validation of untrusted input in Printing.
  + CVE-2026-10972: Use after free in Ozone.
  + CVE-2026-10973: Uninitialized Use in Dawn.
  + CVE-2026-10974: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-10975: Use after free in WebRTC.
  + CVE-2026-10976: Uninitialized Use in Dawn.
  + CVE-2026-10977: Uninitialized Use in Skia.
  + CVE-2026-10978: Use after free in Chromoting.
  + CVE-2026-10979: Out of bounds read in ANGLE.
  + CVE-2026-10980: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-10981: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-10982: Use after free in WebXR.
  + CVE-2026-10983: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-10984: Inappropriate implementation in Accessibility.
  + CVE-2026-10985: Out of bounds read in Skia.
  + CVE-2026-10986: Integer overflow in Media.
  + CVE-2026-10987: Integer overflow in V8.
  + CVE-2026-10988: Use after free in Views.
  + CVE-2026-10989: Inappropriate implementation in V8.
  + CVE-2026-10990: Use after free in Glic.
  + CVE-2026-10991: Use after free in V8.
  + CVE-2026-10992: Insufficient data validation in Animation.
  + CVE-2026-10993: Heap buffer overflow in Skia.
  + CVE-2026-10994: Uninitialized Use in ANGLE.
  + CVE-2026-10995: Heap buffer overflow in TabStrip.
  + CVE-2026-10996: Inappropriate implementation in Workers.
  + CVE-2026-10997: Insufficient policy enforcement in Extensions.
  + CVE-2026-10998: Out of bounds read in Media.
  + CVE-2026-10999: Out of bounds memory access in ANGLE.
  + CVE-2026-11000: Use after free in Fonts.
  + CVE-2026-11001: Incorrect security UI in Payments.
  + CVE-2026-11002: Use after free in Autofill.
  + CVE-2026-11003: Use after free in WebRTC.
  + CVE-2026-11004: Out of bounds read in ANGLE.
  + CVE-2026-11005: Out of bounds read in ANGLE.
  + CVE-2026-11006: Out of bounds read in Dawn.
  + CVE-2026-11007: Insufficient validation of untrusted input in WebView.
  + CVE-2026-11008: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-11009: Use after free in USB.
  + CVE-2026-11010: Use after free in WebShare.
  + CVE-2026-11011: Insufficient policy enforcement in Password Manager.
  + CVE-2026-11012: Use after free in Serial.
  + CVE-2026-11013: Insufficient validation of untrusted input in Network.
  + CVE-2026-11014: Insufficient policy enforcement in Extensions.
  + CVE-2026-11015: Out of bounds read in WebGPU.
  + CVE-2026-11016: Insufficient validation of untrusted input in Network.
  + CVE-2026-11017: Inappropriate implementation in Link Preview.
  + CVE-2026-11018: Insufficient policy enforcement in Actor.
  + CVE-2026-11019: Inappropriate implementation in Payments.
  + CVE-2026-11020: Inappropriate implementation in Extensions.
  + CVE-2026-11021: Insufficient validation of untrusted input in GPU.
  + CVE-2026-11022: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-11023: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-11024: Stack buffer overflow in Skia.
  + CVE-2026-11025: Insufficient policy enforcement in Navigation.
  + CVE-2026-11026: Insufficient policy enforcement in Extensions.
  + CVE-2026-11027: Insufficient validation of untrusted input in Glic.
  + CVE-2026-11028: Use after free in Media.
  + CVE-2026-11029: Insufficient validation
    of untrusted input in Drag and Drop.
  + CVE-2026-11030: Use after free in Network.
  + CVE-2026-11031: Insufficient validation
    of untrusted input in Password Manager.
  + CVE-2026-11032: Insufficient data validation in Password Manager.
  + CVE-2026-11033: Uninitialized Use in WebML.
  + CVE-2026-11034: Insufficient validation
    of untrusted input in Tab Group Sync.
  + CVE-2026-11035: Insufficient validation of untrusted input in Custom Tabs.
  + CVE-2026-11036: Inappropriate implementation in DOM.
  + CVE-2026-11037: Out of bounds write in Codecs.
  + CVE-2026-11038: Insufficient validation of
    untrusted input in Subresource Integrity.
  + CVE-2026-11039: Uninitialized Use in Skia.
  + CVE-2026-11040: Use after free in ANGLE.
  + CVE-2026-11041: Insufficient validation of untrusted input in Media.
  + CVE-2026-11042: Use after free in Views.
  + CVE-2026-11043: Out of bounds write in ANGLE.
  + CVE-2026-11044: Integer overflow in ANGLE.
  + CVE-2026-11045: Insufficient validation of untrusted input in GPU.
  + CVE-2026-11046: Insufficient validation of untrusted input in Media.
  + CVE-2026-11047: Insufficient validation of untrusted input in Base.
  + CVE-2026-11048: Inappropriate implementation in Extensions.
  + CVE-2026-11049: Use after free in Password Manager.
  + CVE-2026-11050: Use after free in V8.
  + CVE-2026-11051: Out of bounds read in ANGLE.
  + CVE-2026-11052: Type Confusion in GPU.
  + CVE-2026-11053: VULNERABILITY in WebRTC.
  + CVE-2026-11054: Use after free in WebRTC.
  + CVE-2026-11055: Use after free in ANGLE.
  + CVE-2026-11056: Insufficient validation
    of untrusted input in SiteIsolation.
  + CVE-2026-11057: Uninitialized Use in Skia.
  + CVE-2026-11058: Integer overflow in CredentialProvider.
  + CVE-2026-11059: Use after free in Blink.
  + CVE-2026-11060: Use after free in Media.
  + CVE-2026-11061: Out of bounds read in ANGLE.
  + CVE-2026-11062: Insufficient policy enforcement in Extensions.
  + CVE-2026-11063: Insufficient validation of untrusted input in WebNN.
  + CVE-2026-11064: Uninitialized Use in GPU.
  + CVE-2026-11065: Use after free in ANGLE.
  + CVE-2026-11066: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-11067: Uninitialized Use in Dawn.
  + CVE-2026-11068: Use after free in WebSockets.
  + CVE-2026-11069: Insufficient validation of untrusted input in Cast.
  + CVE-2026-11070: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-11071: Use after free in Base.
  + CVE-2026-11072: Use after free in WebView.
  + CVE-2026-11073: Use after free in WebGL.
  + CVE-2026-11074: Use after free in WebRTC.
  + CVE-2026-11075: Out of bounds read in V8.
  + CVE-2026-11076: Type Confusion in CSS.
  + CVE-2026-11077: Out of bounds read in Dawn.
  + CVE-2026-11078: Insufficient validation of untrusted input in FileSystem.
  + CVE-2026-11079: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-11080: Use after free in WebView.
  + CVE-2026-11081: Policy bypass in Canvas.
  + CVE-2026-11082: Use after free in GPU.
  + CVE-2026-11083: Inappropriate implementation in Password Manager.
  + CVE-2026-11084: Inappropriate implementation in Password Manager.
  + CVE-2026-11085: Integer overflow in GPU.
  + CVE-2026-11086: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-11087: Uninitialized Use in ANGLE.
  + CVE-2026-11088: Integer overflow in ANGLE.
  + CVE-2026-11089: Uninitialized Use in Media.
  + CVE-2026-11090: Uninitialized Use in ANGLE.
  + CVE-2026-11091: Inappropriate implementation in Dawn.
  + CVE-2026-11092: Insufficient policy enforcement in DevTools.
  + CVE-2026-11093: Insufficient validation of untrusted input in Printing.
  + CVE-2026-11094: Use after free in Codecs.
  + CVE-2026-11095: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-11096: Out of bounds read in WebRTC.
  + CVE-2026-11097: Inappropriate implementation in WebView.
  + CVE-2026-11098: Insufficient validation of untrusted input in GPU.
  + CVE-2026-11099: Vulnerability in Skia.
  + CVE-2026-11100: Use after free in File Input.
  + CVE-2026-11101: Uninitialized Use in Dawn.
  + CVE-2026-11102: Inappropriate implementation in Isolated Web Apps.
  + CVE-2026-11103: Inappropriate implementation in Installer.
  + CVE-2026-11104: Uninitialized Use in ANGLE.
  + CVE-2026-11105: Insufficient validation of untrusted input in WebUI.
  + CVE-2026-11106: Inappropriate implementation in Media.
  + CVE-2026-11107: Inappropriate implementation in Downloads.
  + CVE-2026-11108: Inappropriate implementation in NFC.
  + CVE-2026-11109: Uninitialized Use in ANGLE.
  + CVE-2026-11110: Uninitialized Use in ANGLE.
  + CVE-2026-11111: Out of bounds read in ANGLE.
  + CVE-2026-11112: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-11113: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-11114: Use after free in Device Trust.
  + CVE-2026-11115: Use after free in Updater.
  + CVE-2026-11116: Use after free in Chromoting.
  + CVE-2026-11117: Use after free in Views.
  + CVE-2026-11118: Use after free in WebRTC.
  + CVE-2026-11119: Insufficient validation of untrusted input in GPU.
  + CVE-2026-11120: Insufficient validation of
    untrusted input in Enterprise Reporting.
  + CVE-2026-11121: Insufficient validation of untrusted input in Skia.
  + CVE-2026-11122: Inappropriate implementation in Keyboard.
  + CVE-2026-11123: Uninitialized Use in ANGLE.
  + CVE-2026-11124: Heap buffer overflow in Skia.
  + CVE-2026-11125: Use after free in Compositing.
  + CVE-2026-11126: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-11127: Inappropriate implementation in WebAPKs.
  + CVE-2026-11128: Insufficient validation of untrusted input in Web Share.
  + CVE-2026-11129: Inappropriate implementation in Extensions.
  + CVE-2026-11130: Use after free in Media.
  + CVE-2026-11131: Use after free in Autofill.
  + CVE-2026-11132: Policy bypass in Paint.
  + CVE-2026-11133: Insufficient policy enforcement in Paint.
  + CVE-2026-11134: Insufficient data validation in Media.
  + CVE-2026-11135: Insufficient policy enforcement in Autofill.
  + CVE-2026-11136: Use after free in Canvas.
  + CVE-2026-11137: Uninitialized Use in ANGLE.
  + CVE-2026-11138: Uninitialized Use in ANGLE.
  + CVE-2026-11139: Policy bypass in Paint.
  + CVE-2026-11140: Insufficient validation of untrusted input in Chromecast.
  + CVE-2026-11141: Uninitialized Use in Audio.
  + CVE-2026-11142: Policy bypass in Paint.
  + CVE-2026-11143: Heap buffer overflow in Extensions.
  + CVE-2026-11144: Use after free in Media.
  + CVE-2026-11145: Race in Geolocation.
  + CVE-2026-11146: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-11147: Use after free in WebML.
  + CVE-2026-11148: Inappropriate implementation in Payments.
  + CVE-2026-11149: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-11150: Inappropriate implementation in XML.
  + CVE-2026-11151: Insufficient validation
    of untrusted input in Password Manager.
  + CVE-2026-11152: Object lifecycle issue in Dawn.
  + CVE-2026-11153: Side-channel information leakage in Forms.
  + CVE-2026-11154: Use after free in Dawn.
  + CVE-2026-11155: Insufficient policy enforcement in CSS.
  + CVE-2026-11156: Inappropriate implementation in CSS.
  + CVE-2026-11157: Script injection in Accessibility.
  + CVE-2026-11158: Insufficient validation of untrusted input in Downloads.
  + CVE-2026-11159: Uninitialized Use in Skia.
  + CVE-2026-11160: Out of bounds read in Input.
  + CVE-2026-11161: Insufficient data validation in DataTransfer.
  + CVE-2026-11162: Insufficient policy enforcement in CSS.
  + CVE-2026-11163: Use after free in Messages.
  + CVE-2026-11164: Use after free in Blink.
  + CVE-2026-11165: Use after free in WebMIDI.
  + CVE-2026-11166: Inappropriate implementation in SVG.
  + CVE-2026-11167: Inappropriate implementation in WebView.
  + CVE-2026-11168: Insufficient policy enforcement in Extensions.
  + CVE-2026-11169: Inappropriate implementation in XML.
  + CVE-2026-11170: Inappropriate implementation in Chromoting.
  + CVE-2026-11171: Integer overflow in Blink.
  + CVE-2026-11172: Incorrect security UI in Contact Picker.
  + CVE-2026-11173: Out of bounds write in V8.
  + CVE-2026-11174: Insufficient policy enforcement in Site Isolation.
  + CVE-2026-11175: Incorrect security UI in Messages.
  + CVE-2026-11176: Inappropriate implementation in Media.
  + CVE-2026-11177: Use after free in Omnibox.
  + CVE-2026-11178: Policy bypass in WebView.
  + CVE-2026-11179: Inappropriate implementation in ORB.
  + CVE-2026-11180: Policy bypass in SVG.
  + CVE-2026-11181: Inappropriate implementation in Media Session.
  + CVE-2026-11182: Inappropriate implementation in SVG.
  + CVE-2026-11183: Out of bounds read in GWP-ASan.
  + CVE-2026-11184: Insufficient policy enforcement in Actor.
  + CVE-2026-11185: Use after free in V8.
  + CVE-2026-11186: Inappropriate implementation in CSS.
  + CVE-2026-11187: Insufficient policy enforcement in Glic.
  + CVE-2026-11188: Use after free in USB.
  + CVE-2026-11189: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-11190: Insufficient policy enforcement in Extensions.
  + CVE-2026-11191: Out of bounds memory access in ANGLE.
  + CVE-2026-11192: Insufficient validation
    of untrusted input in Password Manager.
  + CVE-2026-11193: Insufficient policy enforcement in Password Manager.
  + CVE-2026-11194: Inappropriate implementation in Network.
  + CVE-2026-11195: Inappropriate implementation in MHTML.
  + CVE-2026-11196: Type Confusion in XML.
  + CVE-2026-11197: Insufficient policy enforcement in Workers.
  + CVE-2026-11198: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-11199: Insufficient validation of untrusted input in WebRTC.
  + CVE-2026-11200: Inappropriate implementation in WebRTC.
  + CVE-2026-11201: Use after free in ServiceWorker.
  + CVE-2026-11202: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-11203: Policy bypass in GPU.
  + CVE-2026-11204: Inappropriate implementation in Signin.
  + CVE-2026-11205: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-11206: Policy bypass in ServiceWorker.
  + CVE-2026-11207: Insufficient validation of untrusted input in Autofill.
  + CVE-2026-11208: Use after free in Codecs.
  + CVE-2026-11209: Insufficient policy enforcement in Passwords.
  + CVE-2026-11210: Insufficient policy enforcement in Safe Browsing.
  + CVE-2026-11211: Integer overflow in V8.
  + CVE-2026-11212: Insufficient policy enforcement in DevTools.
  + CVE-2026-11213: Insufficient validation
    of untrusted input in Reading Mode.
  + CVE-2026-11214: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-11215: Inappropriate implementation in Cronet.
  + CVE-2026-11216: Incorrect security UI in File Input.
  + CVE-2026-11217: Insufficient policy enforcement in Fenced Frames.
  + CVE-2026-11218: Inappropriate implementation in PlatformIntegration.
  + CVE-2026-11219: Insufficient data validation in Navigation.
  + CVE-2026-11220: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-11221: Insufficient validation of untrusted input in PointerLock.
  + CVE-2026-11222: Incorrect security UI in Tab Strip.
  + CVE-2026-11223: Insufficient validation of untrusted input in Network.
  + CVE-2026-11224: Use after free in Chromoting.
  + CVE-2026-11225: Incorrect security UI in WebUI.
  + CVE-2026-11226: Insufficient policy enforcement in PreviewTab.
  + CVE-2026-11227: Incorrect security UI in Tab Hover Cards.
  + CVE-2026-11228: Incorrect security UI in File Input.
  + CVE-2026-11229: Insufficient policy enforcement in Enterprise.
  + CVE-2026-11230: Use after free in Extensions.
  + CVE-2026-11231: Inappropriate implementation in Safe Browsing.
  + CVE-2026-11232: Inappropriate implementation in TabGroups.
  + CVE-2026-11233: Insufficient validation
    of untrusted input in FoldableAPIs.
  + CVE-2026-11234: Insufficient policy enforcement in FoldableAPIs.
  + CVE-2026-11235: Insufficient validation of untrusted input in Compositing.
  + CVE-2026-11236: Insufficient policy enforcement in Web Bluetooth.
  + CVE-2026-11237: Insufficient validation of untrusted input in Media.
  + CVE-2026-11238: Inappropriate implementation in DevTools.
  + CVE-2026-11239: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-11240: Insufficient validation of untrusted input in Loader.
  + CVE-2026-11241: Insufficient validation of untrusted input in Cast.
  + CVE-2026-11242: Insufficient validation of untrusted input in Plugins.
  + CVE-2026-11243: Incorrect security UI in Downloads.
  + CVE-2026-11244: Insufficient validation
    of untrusted input in WebAuthentication.
  + CVE-2026-11245: Inappropriate implementation in Payments.
  + CVE-2026-11246: Insufficient validation of untrusted input in IndexedDB.
  + CVE-2026-11247: Insufficient policy enforcement in CustomTabs.
  + CVE-2026-11248: Policy bypass in Google Lens.
  + CVE-2026-11249: Use after free in Network.
  + CVE-2026-11250: Inappropriate implementation in DevTools.
  + CVE-2026-11251: Insufficient validation
    of untrusted input in Password Manager.
  + CVE-2026-11252: Policy bypass in Content Settings.
  + CVE-2026-11253: Race in Permissions.
  + CVE-2026-11254: Inappropriate implementation in Permissions.
  + CVE-2026-11255: Insufficient validation
    of untrusted input in Storage Access API.
  + CVE-2026-11256: Out of bounds read in GPU.
  + CVE-2026-11257: Inappropriate implementation in Browser.
  + CVE-2026-11258: Inappropriate implementation in File System Access.
  + CVE-2026-11259: Insufficient validation of untrusted input in Cast.
  + CVE-2026-11260: Policy bypass in Permissions.
  + CVE-2026-11261: Insufficient validation of untrusted input in PDF.
  + CVE-2026-11262: Use after free in TabStrip.
  + CVE-2026-11263: Insufficient policy enforcement in WebAuthentication.
  + CVE-2026-11264: Policy bypass in Content Security Policy.
  + CVE-2026-11265: Insufficient data validation in Autofill.
  + CVE-2026-11266: Policy bypass in SafeBrowsing.
  + CVE-2026-11267: Insufficient policy enforcement in Extensions.
  + CVE-2026-11268: Uninitialized Use in ANGLE.
  + CVE-2026-11269: Inappropriate implementation in Extensions.
  + CVE-2026-11270: Inappropriate implementation in UI.
  + CVE-2026-11271: Incorrect security UI in Passwords.
  + CVE-2026-11272: Insufficient validation
    of untrusted input in Reading List.
  + CVE-2026-11273: Insufficient validation of untrusted input in Omnibox.
  + CVE-2026-11274: Inappropriate implementation in DOM Distiller.
  + CVE-2026-11275: Insufficient policy enforcement in Page Info.
  + CVE-2026-11276: Inappropriate implementation in Cast.
  + CVE-2026-11277: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-11278: Inappropriate implementation in CustomTabs.
  + CVE-2026-11279: Out of bounds read in DevTools.
  + CVE-2026-11280: Insufficient validation of untrusted input in Signin.
  + CVE-2026-11281: Integer overflow in Chromoting.
  + CVE-2026-11282: Policy bypass in Sandbox.
  + CVE-2026-11283: Policy bypass in Shortcuts.
  + CVE-2026-11284: Side-channel information leakage in PerformanceAPIs.
  + CVE-2026-11285: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-11286: Insufficient validation of untrusted input in Wallet.
  + CVE-2026-11287: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-11288: Policy bypass in CSS.
  + CVE-2026-11289: Side-channel information leakage in Paint.
  + CVE-2026-11290: Integer overflow in WebView.
  + CVE-2026-11291: Policy bypass in Android Autofill.
  + CVE-2026-11292: Policy bypass in Blink.
  + CVE-2026-11293: Use after free in Input.
  + CVE-2026-11294: Inappropriate implementation in Passwords.
  + CVE-2026-11295: Inappropriate implementation in WebView.
  + CVE-2026-11296: Inappropriate implementation in ImageCapture.
  + CVE-2026-11297: Insufficient validation of untrusted input in Reader Mode.
  + CVE-2026-11298: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-11299: Out of bounds read in Fonts.
  + CVE-2026-11300: Inappropriate implementation in Permissions.
  + CVE-2026-11301: Out of bounds read in LiveCaption.
  + CVE-2026-11302: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-11303: Use after free in PDFium.
  + CVE-2026-11304: Use after free in PDFium.
  + CVE-2026-11305: Use after free in PDFium.
  + CVE-2026-11306: Use after free in PDFium.
  + CVE-2026-11307: Use after free in PDFium.
  + CVE-2026-11308: Inappropriate implementation in Extensions.
  + CVE-2026-11309: Insufficient policy enforcement in History.
  + CVE-2026-11628: Use after free in Ozone.
  + CVE-2026-11629: Use after free in Ozone.
  + CVE-2026-11630: Use after free in File Input.
  + CVE-2026-11631: Use after free in Aura.
  + CVE-2026-11632: Use after free in TabStrip.
  + CVE-2026-11633: Use after free in Bluetooth.
  + CVE-2026-11634: Use after free in Gamepad.
  + CVE-2026-11635: Use after free in Bluetooth.
  + CVE-2026-11636: Use after free in Autofill.
  + CVE-2026-11637: Use after free in Views.
  + CVE-2026-11638: Use after free in Printing.
  + CVE-2026-11639: Use after free in Compositing.
  + CVE-2026-11640: Integer overflow in libyuv.
  + CVE-2026-11641: Use after free in Bluetooth.
  + CVE-2026-11642: Use after free in Web Apps.
  + CVE-2026-11643: Use after free in Proxy.
  + CVE-2026-11644: Use after free in Views.
  + CVE-2026-11645: Out of bounds memory access in V8.
  + CVE-2026-11646: Use after free in ViewTransitions.
  + CVE-2026-11647: Use after free in Printing.
  + CVE-2026-11648: Use after free in FullScreen.
  + CVE-2026-11649: Use after free in V8.
  + CVE-2026-11650: Use after free in V8.
  + CVE-2026-11651: Use after free in Network.
  + CVE-2026-11652: Use after free in Extensions.
  + CVE-2026-11653: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-11654: Use after free in CameraCapture.
  + CVE-2026-11655: Integer overflow in Media.
  + CVE-2026-11656: Use after free in ServiceWorker.
  + CVE-2026-11657: Use after free in Payments.
  + CVE-2026-11658: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-11659: Insufficient validation of untrusted input in UI.
  + CVE-2026-11660: Insufficient validation
    of untrusted input in New Tab Page.
  + CVE-2026-11661: Use after free in Views.
  + CVE-2026-11662: Type Confusion in Bindings.
  + CVE-2026-11663: Use after free in Skia.
  + CVE-2026-11664: Use after free in Payments.
  + CVE-2026-11665: Out of bounds read in Dawn.
  + CVE-2026-11666: Insufficient validation of untrusted input in Input.
  + CVE-2026-11667: Out of bounds read in WebRTC.
  + CVE-2026-11668: Uninitialized Use in Codecs.
  + CVE-2026-11669: Integer overflow in Media.
  + CVE-2026-11670: Use after free in PDF.
  + CVE-2026-11671: Use after free in Navigation.
  + CVE-2026-11672: Out of bounds write in GPU.
  + CVE-2026-11673: Use after free in InterestGroups.
  + CVE-2026-11674: Use after free in Guest View.
  + CVE-2026-11675: Insufficient validation of untrusted input in Skia.
  + CVE-2026-11676: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-11677: Race in Network.
  + CVE-2026-11678: Integer overflow in libyuv.
  + CVE-2026-11679: Use after free in Codecs.
  + CVE-2026-11680: Use after free in Media.
  + CVE-2026-11681: Use after free in Ozone.
  + CVE-2026-11682: Insufficient validation of untrusted input in Views.
  + CVE-2026-11683: Use after free in WebCodecs.
  + CVE-2026-11684: Insufficient policy enforcement in Network.
  + CVE-2026-11685: Insufficient data validation in MediaCapture.
  + CVE-2026-11686: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-11687: Use after free in Dawn.
  + CVE-2026-11688: Object lifecycle issue in SVG.
  + CVE-2026-11689: Insufficient validation of untrusted input in Passwords.
  + CVE-2026-11690: Out of bounds read and write in Media.
  + CVE-2026-11691: Insufficient validation
    of untrusted input in New Tab Page.
  + CVE-2026-11692: Use after free in Read Anything.
  + CVE-2026-11693: Inappropriate implementation in Plugins.
  + CVE-2026-11694: Use after free in ServiceWorker.
  + CVE-2026-11695: Inappropriate implementation in Passwords.
  + CVE-2026-11696: Uninitialized Use in Video.
  + CVE-2026-11697: Insufficient validation of untrusted input in UI.
  + CVE-2026-11698: Use after free in Bluetooth.
  + CVE-2026-11699: Use after free in Bluetooth.
  + CVE-2026-11700: Use after free in Tracing.
  + CVE-2026-11701: Insufficient validation of untrusted input in Guest View.
  + CVE-2026-12007: Use after free Core.
  + CVE-2026-12008: Use after free DigitalCredentials.
  + CVE-2026-12009: Insufficient validation of untrusted input Accessibility.
  + CVE-2026-12010: Heap buffer overflow GPU.
  + CVE-2026-12011: Use after free WebMIDI.
  + CVE-2026-12012: Use after free Network.
  + CVE-2026-12014: Use after free Cast.
  + CVE-2026-12015: Use after free Autofill.
  + CVE-2026-12016: Insufficient validation of untrusted input DevTools.
  + CVE-2026-12017: Insufficient validation of untrusted input Extensions.
  + CVE-2026-12018: Inappropriate implementation Mojo.
  + CVE-2026-12019: Out of bounds write Codecs.
  + CVE-2026-12020: Use after free Autofill.
  + CVE-2026-12022: Race Safe Browsing.
  + CVE-2026-12023: Use after free GPU.
  + CVE-2026-12024: Insufficient policy enforcement DevTools.
  + CVE-2026-12025: Insufficient validation of untrusted input Network.
  + CVE-2026-12026: Out of bounds read Video.
  + CVE-2026-12027: Insufficient policy enforcement Headless.
  + CVE-2026-12028: Use after free GPU.
  + CVE-2026-12029: Use after free Video.
  + CVE-2026-12030: Heap buffer overflow GPU.
  + CVE-2026-12031: Inappropriate implementation Views.
  + CVE-2026-12032: Inappropriate implementation Passwords.
  + CVE-2026-12033: Out of bounds read VideoCapture.
  + CVE-2026-12034: Insufficient validation
    of untrusted input Linux Toolkit Theming.
  + CVE-2026-12035: Use after free Views.
  + CVE-2026-12437: Use after free in WebShare.
  + CVE-2026-12438: Inappropriate implementation in WebView.
  + CVE-2026-12439: Use after free in Digital Credentials.
  + CVE-2026-12440: Use after free in DigitalCredentials.
  + CVE-2026-12441: Use after free in File Input.
  + CVE-2026-12442: Use after free in Passwords.
  + CVE-2026-12443: Use after free in Web Authentication.
  + CVE-2026-12444: Out of bounds read in Chromoting.
  + CVE-2026-12445: Use after free in Extensions.
  + CVE-2026-12446: Insufficient data validation in Passwords.
  + CVE-2026-12447: Heap buffer overflow in WebRTC.
  + CVE-2026-12448: Inappropriate implementation in WebView.
  + CVE-2026-12449: Use after free in Chromoting.
  + CVE-2026-12450: Inappropriate implementation in Media.
  + CVE-2026-12451: Use after free in DigitalCredentials.
  + CVE-2026-12452: Use after free in Downloads.
  + CVE-2026-12453: Insufficient validation of untrusted input in Input.
  + CVE-2026-12454: Race in Safe Browsing.
  + CVE-2026-12455: Use after free in Tab Strip.
  + CVE-2026-12456: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-12457: Insufficient data validation in Extensions.
  + CVE-2026-12458: Incorrect security UI in Passwords.
  + CVE-2026-12459: Inappropriate implementation in Serial.
  + CVE-2026-12460: Insufficient policy enforcement in File System Access.
  + CVE-2026-12461: Out of bounds read in WebRTC.
  + CVE-2026-12462: Use after free in Media.
  + CVE-2026-12463: Inappropriate implementation in Views.
  + CVE-2026-12464: Use after free in Browser.
  + CVE-2026-12465: Insufficient validation of untrusted input in Metrics.
  + CVE-2026-12466: Heap buffer overflow in WebRTC.
  + CVE-2026-12467: Use after free in Extensions.
  + CVE-2026-12468: Inappropriate implementation in Updater.
  + CVE-2026-12469: Uninitialized Use in GPU.
  + CVE-2026-13021: Inappropriate implementation
    in DeviceBoundSessionCredentials.
  + CVE-2026-13022: Inappropriate implementation in Autofill.
  + CVE-2026-13023: Uninitialized Use in GPU.
  + CVE-2026-13024: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-13025: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-13026: Use after free in Digital Credentials.
  + CVE-2026-13027: Use after free in FileSystem.
  + CVE-2026-13028: Use after free in WebGL.
  + CVE-2026-13029: Use after free in Web Authentication.
  + CVE-2026-13030: Uninitialized Use in GPU.
  + CVE-2026-13031: Use after free in Blink.
  + CVE-2026-13032: Use after free in WebGL.
  + CVE-2026-13033: Out of bounds read in Blink>InterestGroups.
  + CVE-2026-13034: Inappropriate implementation in Passwords.
  + CVE-2026-13035: Use after free in Bluetooth.
  + CVE-2026-13036: Use after free in Blink.
  + CVE-2026-13037: Use after free in WebView.
  + CVE-2026-13038: Use after free in Autofill.
  + CVE-2026-13281: Integer overflow in Mojo.
  + CVE-2026-13282: Use after free in Payments.
  + CVE-2026-13283: Use after free in AdFilter.
  + CVE-2026-13774: Use after free in Extensions.
  + CVE-2026-13775: Use after free in GPU.
  + CVE-2026-13776: Type Confusion in Dawn.
  + CVE-2026-13777: Insufficient validation of untrusted input in iOSWeb.
  + CVE-2026-13778: Use after free in WebUSB.
  + CVE-2026-13779: Use after free in Chromoting.
  + CVE-2026-13780: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-13781: Insufficient validation of untrusted input in Skia.
  + CVE-2026-13782: Use after free in Browser.
  + CVE-2026-13783: Use after free in Views.
  + CVE-2026-13784: Use after free in Views.
  + CVE-2026-13785: Use after free in Bluetooth.
  + CVE-2026-13786: Use after free in Ozone.
  + CVE-2026-13787: Use after free in Chromoting.
  + CVE-2026-13788: Use after free in Fullscreen.
  + CVE-2026-13790: Side-channel information leakage in Scroll.
  + CVE-2026-13791: Insufficient validation of untrusted input in Downloads.
  + CVE-2026-13792: Use after free in Touchbar.
  + CVE-2026-13793: Insufficient policy enforcement in SVG.
  + CVE-2026-13794: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-13795: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-13796: Integer overflow in Chromecast.
  + CVE-2026-13797: Insufficient validation of untrusted input in Chromecast.
  + CVE-2026-13798: Heap buffer overflow in Chromecast.
  + CVE-2026-13799: Use after free in QUIC.
  + CVE-2026-13800: Inappropriate implementation in Updater.
  + CVE-2026-13801: Integer overflow in Chromecast.
  + CVE-2026-13802: Use after free in Views.
  + CVE-2026-13803: Type Confusion in Chrome Tabs.
  + CVE-2026-13804: Use after free in Chromecast.
  + CVE-2026-13805: Use after free in GFX.
  + CVE-2026-13806: Insufficient validation
    of untrusted input in Accessibility.
  + CVE-2026-13807: Use after free in Import.
  + CVE-2026-13808: Insufficient data validation in Chrome for iOS.
  + CVE-2026-13809: Side-channel information leakage in Safe Browsing.
  + CVE-2026-13810: Inappropriate implementation in Input.
  + CVE-2026-13811: Use after free in IME.
  + CVE-2026-13812: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13813: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13814: Use after free in Views.
  + CVE-2026-13815: Use after free in Blink.
  + CVE-2026-13816: Insufficient validation of untrusted input in File Input.
  + CVE-2026-13817: Insufficient validation of untrusted input in Glic.
  + CVE-2026-13818: Inappropriate implementation in Passwords.
  + CVE-2026-13819: Out of bounds read in ANGLE.
  + CVE-2026-13820: Out of bounds read in Skia.
  + CVE-2026-13821: Use after free in Canvas.
  + CVE-2026-13822: Inappropriate implementation in Extensions.
  + CVE-2026-13823: Use after free in Glic.
  + CVE-2026-13824: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-13825: Uninitialized Use in Dawn.
  + CVE-2026-13826: Inappropriate implementation in Autofill.
  + CVE-2026-13827: Use after free in Updater.
  + CVE-2026-13828: Inappropriate implementation in Enterprise.
  + CVE-2026-13829: Insufficient validation of untrusted input in Settings.
  + CVE-2026-13830: Use after free in Chromoting.
  + CVE-2026-13831: Use after free in GPU.
  + CVE-2026-13832: Use after free in Headless.
  + CVE-2026-13833: Uninitialized Use in ANGLE.
  + CVE-2026-13834: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-13835: Inappropriate implementation in XML.
  + CVE-2026-13836: Inappropriate implementation in CSS.
  + CVE-2026-13837: Inappropriate implementation in CSS.
  + CVE-2026-13838: Inappropriate implementation in CSS.
  + CVE-2026-13839: Inappropriate implementation in CSS.
  + CVE-2026-13840: Insufficient policy enforcement in Canvas.
  + CVE-2026-13841: Integer overflow in Skia.
  + CVE-2026-13842: Incorrect security UI in Chrome for iOS.
  + CVE-2026-13843: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13844: Use after free in Updater.
  + CVE-2026-13845: Use after free in DOM.
  + CVE-2026-13846: Use after free in USB.
  + CVE-2026-13847: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13848: Use after free in Forms.
  + CVE-2026-13849: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-13850: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13851: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-13852: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-13853: Use after free in Journeys.
  + CVE-2026-13854: Use after free in Ozone.
  + CVE-2026-13855: Use after free in Ozone.
  + CVE-2026-13856: Insufficient validation of untrusted input in Speech.
  + CVE-2026-13857: Inappropriate implementation in Geometry.
  + CVE-2026-13858: Out of bounds read in FFmpeg.
  + CVE-2026-13859: Inappropriate implementation in ANGLE.
  + CVE-2026-13860: Incorrect security UI in Autofill.
  + CVE-2026-13861: Use after free in Core.
  + CVE-2026-13862: Insufficient policy enforcement
    in Web Authentication (Passkeys & Security Keys).
  + CVE-2026-13863: Insufficient validation of untrusted input in CustomTabs.
  + CVE-2026-13864: Insufficient policy enforcement in WebHID.
  + CVE-2026-13865: Insufficient validation of untrusted input in Enterprise.
  + CVE-2026-13866: Insufficient validation of untrusted input in Input.
  + CVE-2026-13867: Inappropriate implementation in Geolocation.
  + CVE-2026-13868: Inappropriate implementation in Network.
  + CVE-2026-13869: Use after free in Device.
  + CVE-2026-13870: Use after free in WebView.
  + CVE-2026-13871: Insufficient data validation in GuestView.
  + CVE-2026-13872: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-13873: Out of bounds memory access in Layout.
  + CVE-2026-13874: Inappropriate implementation in DataTransfer.
  + CVE-2026-13875: Insufficient validation of untrusted input in GPU.
  + CVE-2026-13876: Inappropriate implementation in Network.
  + CVE-2026-13877: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-13878: Use after free in Bluetooth.
  + CVE-2026-13879: Use after free in Bluetooth.
  + CVE-2026-13880: Use after free in USB.
  + CVE-2026-13881: Insufficient data validation in WebAppInstalls.
  + CVE-2026-13882: Inappropriate implementation in USB.
  + CVE-2026-13883: Type Confusion in ANGLE.
  + CVE-2026-13884: Heap buffer overflow in Chromecast.
  + CVE-2026-13885: Use after free in Skia.
  + CVE-2026-13886: Policy bypass in Isolated Web Apps.
  + CVE-2026-13887: Insufficient policy enforcement in NFC.
  + CVE-2026-13888: Use after free in Extensions.
  + CVE-2026-13889: Insufficient validation
    of untrusted input in WebAuthentication.
  + CVE-2026-13890: Out of bounds read in Chromecast.
  + CVE-2026-13891: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-13892: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-13893: Insufficient validation of untrusted input in WebUI.
  + CVE-2026-13894: Insufficient policy enforcement in Network.
  + CVE-2026-13895: Inappropriate implementation in Autofill.
  + CVE-2026-13896: Insufficient policy enforcement in Glic.
  + CVE-2026-13897: Insufficient policy enforcement in Chromecast.
  + CVE-2026-13898: Use after free in Cast Receiver.
  + CVE-2026-13899: Use after free in HTML.
  + CVE-2026-13900: Insufficient validation of untrusted input in Chromecast.
  + CVE-2026-13901: Insufficient validation of untrusted input in Serial.
  + CVE-2026-13902: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-13903: Insufficient policy enforcement in Bluetooth.
  + CVE-2026-13904: Incorrect security UI in Safe Browsing.
  + CVE-2026-13905: Incorrect security UI in Chrome for iOS.
  + CVE-2026-13906: Out of bounds read in Codecs.
  + CVE-2026-13907: Inappropriate implementation in iOSWeb.
  + CVE-2026-13908: Insufficient validation of untrusted input in Omnibox.
  + CVE-2026-13909: Insufficient policy enforcement in DevTools.
  + CVE-2026-13910: Insufficient policy enforcement in WebXR.
  + CVE-2026-13911: Insufficient data validation in Spellcheck.
  + CVE-2026-13912: Incorrect security UI in Safe Browsing.
  + CVE-2026-13913: Insufficient policy enforcement in Autofill.
  + CVE-2026-13914: Inappropriate implementation in Passwords.
  + CVE-2026-13915: Use after free in Chrome for iOS.
  + CVE-2026-13916: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-13917: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13918: Use after free in Chrome for iOS.
  + CVE-2026-13919: Insufficient data validation in Extensions.
  + CVE-2026-13920: Insufficient validation of untrusted input in Media.
  + CVE-2026-13921: Insufficient validation of
    untrusted input in DeviceBoundSessionCredentials.
  + CVE-2026-13922: Side-channel information leakage in Paint.
  + CVE-2026-13923: Uninitialized Use in GPU.
  + CVE-2026-13924: Insufficient validation of untrusted input in WebView.
  + CVE-2026-13925: Inappropriate implementation in Downloads.
  + CVE-2026-13926: Insufficient validation of untrusted input in Network.
  + CVE-2026-13927: Insufficient validation of untrusted input in UI.
  + CVE-2026-13928: Insufficient validation of untrusted input in Enterprise.
  + CVE-2026-13929: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-13930: Insufficient policy enforcement in Actor.
  + CVE-2026-13931: Inappropriate implementation in Media.
  + CVE-2026-13932: Inappropriate implementation in Sharing.
  + CVE-2026-13933: Insufficient policy enforcement in Passwords.
  + CVE-2026-13934: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-13935: Side-channel information leakage in ComputePressure.
  + CVE-2026-13936: Inappropriate implementation in Passwords.
  + CVE-2026-13937: Insufficient policy enforcement in Passwords.
  + CVE-2026-13938: Integer overflow in Fonts.
  + CVE-2026-13939: Insufficient validation of untrusted input in WebShare.
  + CVE-2026-13940: Uninitialized Use in Cast.
  + CVE-2026-13941: Inappropriate implementation in SiteSettings.
  + CVE-2026-13942: Insufficient validation
    of untrusted input in Video Capture.
  + CVE-2026-13943: Uninitialized Use in CSS.
  + CVE-2026-13944: Inappropriate implementation in DataTransfer.
  + CVE-2026-13945: Insufficient policy enforcement in Extensions.
  + CVE-2026-13946: Inappropriate implementation in ScriptInjections.
  + CVE-2026-13947: Uninitialized Use in XR.
  + CVE-2026-13948: Insufficient policy enforcement in Extensions.
  + CVE-2026-13949: Insufficient policy enforcement in Payments.
  + CVE-2026-13950: Uninitialized Use in GPU.
  + CVE-2026-13951: Policy bypass in USB.
  + CVE-2026-13952: Inappropriate implementation in PerformanceAPIs.
  + CVE-2026-13953: Inappropriate implementation in SplitView.
  + CVE-2026-13954: Insufficient policy enforcement in XML.
  + CVE-2026-13955: Insufficient validation of untrusted input in CustomTabs.
  + CVE-2026-13956: Incorrect security UI in PageInfo.
  + CVE-2026-13957: Incorrect security UI in Extensions.
  + CVE-2026-13958: Uninitialized Use in Codecs.
  + CVE-2026-13959: Insufficient validation of untrusted input in Blink.
  + CVE-2026-13960: Inappropriate implementation in Passwords.
  + CVE-2026-13961: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-13962: Insufficient data validation in PDF.
  + CVE-2026-13963: Inappropriate implementation in DevTools.
  + CVE-2026-13964: Insufficient policy enforcement in WebView.
  + CVE-2026-13965: Use after free in Oilpan.
  + CVE-2026-13966: Inappropriate implementation in History.
  + CVE-2026-13967: Type Confusion in V8.
  + CVE-2026-13968: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-13969: Uninitialized Use in UI.
  + CVE-2026-13970: Uninitialized Use in Media.
  + CVE-2026-13971: Uninitialized Use in Skia.
  + CVE-2026-13972: Inappropriate implementation in Paint.
  + CVE-2026-13973: Inappropriate implementation in UI.
  + CVE-2026-13974: Integer overflow in Safe Browsing.
  + CVE-2026-13975: Out of bounds read in ANGLE.
  + CVE-2026-13976: Heap buffer overflow in Storage.
  + CVE-2026-13977: Inappropriate implementation in HTMLParser.
  + CVE-2026-13978: Insufficient policy enforcement in PageInfo.
  + CVE-2026-13979: Inappropriate implementation in Paint.
  + CVE-2026-13980: Incorrect security UI in Chrome for iOS.
  + CVE-2026-13981: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-13982: Incorrect security UI in Passwords.
  + CVE-2026-13983: Incorrect security UI in Chrome for iOS.
  + CVE-2026-13984: Incorrect security UI in TabStrip.
  + CVE-2026-13985: Inappropriate implementation in MediaCapture.
  + CVE-2026-13986: Inappropriate implementation in Media UI.
  + CVE-2026-13987: Incorrect security UI in Mobile.
  + CVE-2026-13988: Inappropriate implementation in Paint.
  + CVE-2026-13989: Insufficient policy enforcement in PageInfo.
  + CVE-2026-13990: Insufficient validation
    of untrusted input in DataTransfer.
  + CVE-2026-13991: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-13992: Inappropriate implementation in UI.
  + CVE-2026-13993: Incorrect security UI in WebAppInstalls.
  + CVE-2026-13994: Inappropriate implementation in Credential Management.
  + CVE-2026-13995: Insufficient validation of untrusted input in Autofill.
  + CVE-2026-13996: Incorrect security UI in Permissions.
  + CVE-2026-13997: Incorrect security UI in Extensions.
  + CVE-2026-13998: Incorrect security UI in File Input.
  + CVE-2026-13999: Inappropriate implementation in Extensions.
  + CVE-2026-14000: Inappropriate implementation in XML.
  + CVE-2026-14001: Inappropriate implementation in Network.
  + CVE-2026-14002: Inappropriate implementation in Geolocation.
  + CVE-2026-14003: Insufficient policy enforcement in Extensions.
  + CVE-2026-14004: Inappropriate implementation in CSS.
  + CVE-2026-14005: Use after free in Omnibox.
  + CVE-2026-14006: Use after free in Navigation.
  + CVE-2026-14007: Insufficient policy enforcement in PermissionsPolicy.
  + CVE-2026-14008: Uninitialized Use in WebXR.
  + CVE-2026-14009: Insufficient data validation in Passwords.
  + CVE-2026-14010: Uninitialized Use in Codecs.
  + CVE-2026-14011: Out of bounds read in SurfaceCapture.
  + CVE-2026-14012: Side-channel information leakage in CSS.
  + CVE-2026-14013: Inappropriate implementation in SVG.
  + CVE-2026-14014: Inappropriate implementation in Paint.
  + CVE-2026-14015: Inappropriate implementation in WebRTC.
  + CVE-2026-14016: Insufficient policy enforcement in SVG.
  + CVE-2026-14017: Inappropriate implementation in Navigation.
  + CVE-2026-14018: Use after free in Updater.
  + CVE-2026-14019: Inappropriate implementation in Passwords.
  + CVE-2026-14020: Insufficient validation of untrusted input in WebXR.
  + CVE-2026-14021: Insufficient validation
    of untrusted input in StorageAccessAPI.
  + CVE-2026-14022: Insufficient validation of untrusted input in Network.
  + CVE-2026-14023: Insufficient validation
    of untrusted input in SanitizerAPI.
  + CVE-2026-14024: Use after free in Ozone.
  + CVE-2026-14025: Use after free in Views.
  + CVE-2026-14026: Incorrect security UI in SplitView.
  + CVE-2026-14027: Use after free in SignIn.
  + CVE-2026-14028: Incorrect security UI in Chrome for iOS.
  + CVE-2026-14030: Incorrect security UI in SplitView.
  + CVE-2026-14031: Incorrect security UI in File Input.
  + CVE-2026-14032: Use after free in Bluetooth.
  + CVE-2026-14033: Insufficient policy enforcement in Media.
  + CVE-2026-14034: Inappropriate implementation in WebXR.
  + CVE-2026-14035: Insufficient policy enforcement in Bluetooth.
  + CVE-2026-14036: Insufficient policy enforcement in Bluetooth.
  + CVE-2026-14037: Insufficient policy enforcement in GPU.
  + CVE-2026-14038: Insufficient validation
    of untrusted input in New Tab Page.
  + CVE-2026-14039: Insufficient policy enforcement in GetUserMedia.
  + CVE-2026-14040: Use after free in BrowserTag.
  + CVE-2026-14041: Insufficient policy enforcement in Serial.
  + CVE-2026-14042: Inappropriate implementation in Isolated Web Apps.
  + CVE-2026-14043: Use after free in GetUserMedia.
  + CVE-2026-14044: Use after free in ANGLE.
  + CVE-2026-14045: Insufficient validation of untrusted input in Network.
  + CVE-2026-14046: Inappropriate implementation in CustomTabs.
  + CVE-2026-14047: Insufficient policy enforcement in Extensions.
  + CVE-2026-14048: Use after free in Chromecast.
  + CVE-2026-14049: Inappropriate implementation in GPU.
  + CVE-2026-14050: Insufficient policy enforcement in Passwords.
  + CVE-2026-14051: Uninitialized Use in GamepadAPI.
  + CVE-2026-14052: Insufficient policy enforcement in FileSystem.
  + CVE-2026-14053: Insufficient policy enforcement in Extensions.
  + CVE-2026-14054: Insufficient policy enforcement in Network.
  + CVE-2026-14055: Insufficient validation
    of untrusted input in Device Trust.
  + CVE-2026-14056: Insufficient validation of untrusted input in Media.
  + CVE-2026-14057: Insufficient policy enforcement in FedCM.
  + CVE-2026-14058: Policy bypass in Parser.
  + CVE-2026-14059: Insufficient policy enforcement in Related-Website-Sets.
  + CVE-2026-14060: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-14061: Inappropriate implementation in Dawn.
  + CVE-2026-14062: Inappropriate implementation in Views.
  + CVE-2026-14063: Out of bounds memory access in Chromecast.
  + CVE-2026-14064: Use after free in PageInfo.
  + CVE-2026-14065: Insufficient validation of untrusted input in PageInfo.
  + CVE-2026-14066: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-14067: Use after free in Chrome for iOS.
  + CVE-2026-14068: Inappropriate implementation in Omnibox.
  + CVE-2026-14069: Integer overflow in WebNN.
  + CVE-2026-14070: Uninitialized Use in WebNN.
  + CVE-2026-14071: Side-channel information leakage in WebAudio.
  + CVE-2026-14072: Incorrect security UI in SplitView.
  + CVE-2026-14073: Insufficient policy enforcement in WebXR.
  + CVE-2026-14074: Side-channel information leakage in WebAuthentication.
  + CVE-2026-14075: Policy bypass in Chrome for iOS.
  + CVE-2026-14076: Policy bypass in Network.
  + CVE-2026-14077: Incorrect security UI in Select.
  + CVE-2026-14078: Policy bypass in WebRTC.
  + CVE-2026-14079: Policy bypass in Network.
  + CVE-2026-14080: Insufficient validation of untrusted input in TabSwitcher.
  + CVE-2026-14081: Insufficient policy enforcement in DevTools.
  + CVE-2026-14082: Race in Storage.
  + CVE-2026-14083: Insufficient validation of untrusted input in HTML.
  + CVE-2026-14084: Insufficient validation of untrusted input in Chromoting.
  + CVE-2026-14085: Side-channel information leakage in CSS.
  + CVE-2026-14086: Insufficient policy enforcement in HID.
  + CVE-2026-14087: Insufficient validation of untrusted input in WebNN.
  + CVE-2026-14088: Uninitialized Use in Canvas.
  + CVE-2026-14089: Insufficient validation
    of untrusted input in PopupBlocker.
  + CVE-2026-14090: Out of bounds read in CameraCapture.
  + CVE-2026-14091: Use after free in DevTools.
  + CVE-2026-14092: Insufficient policy enforcement in Privacy.
  + CVE-2026-14093: Use after free in Cast.
  + CVE-2026-14094: Use after free in Installer.
  + CVE-2026-14095: Insufficient validation of untrusted input in Browser.
  + CVE-2026-14096: Object lifecycle issue in Input.
  + CVE-2026-14097: Inappropriate implementation in WebAppInstalls.
  + CVE-2026-14098: Inappropriate implementation in CSS.
  + CVE-2026-14099: Use after free in Chrome for iOS.
  + CVE-2026-14100: Insufficient data validation in NetworkCache.
  + CVE-2026-14101: Insufficient policy enforcement in Sandbox.
  + CVE-2026-14102: Use after free in Passwords.
  + CVE-2026-14103: Use after free in SSL.
  + CVE-2026-14104: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-14105: Insufficient policy enforcement in Speech.
  + CVE-2026-14106: Insufficient validation of untrusted input in Text.
  + CVE-2026-14107: Use after free in Scheduling.
  + CVE-2026-14108: Use after free in PDFium.
  + CVE-2026-14109: Insufficient policy enforcement in Mojo.
  + CVE-2026-14110: Inappropriate implementation in DarkMode.
  + CVE-2026-14111: Use after free in WebProtect.
  + CVE-2026-14112: Inappropriate implementation in Enterprise.
  + CVE-2026-14113: Use after free in Updater.
  + CVE-2026-14114: Inappropriate implementation in WebAppInstalls.
  + CVE-2026-14115: Insufficient validation of untrusted input in Cast.
  + CVE-2026-14116: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-14117: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-14118: Insufficient data validation in DevTools.
  + CVE-2026-14119: Type Confusion in Bluetooth.
  + CVE-2026-14120: Inappropriate implementation in DevTools.
  + CVE-2026-14121: Use after free in Chromoting.
  + CVE-2026-14122: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-14123: Incorrect security UI in Chrome for iOS.
  + CVE-2026-14124: Inappropriate implementation in CredentialProvider.
  + CVE-2026-14125: Uninitialized Use in ANGLE.
  + CVE-2026-14126: Incorrect security UI in UI.
  + CVE-2026-14127: Inappropriate implementation in Printing.
  + CVE-2026-14128: Insufficient data validation in Chrome for iOS.
  + CVE-2026-14129: Incorrect security UI in PreviewTab.
  + CVE-2026-14130: Incorrect security UI in Omnibox.
  + CVE-2026-14131: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-14132: Inappropriate implementation in WebXR.
  + CVE-2026-14133: Race in History Embeddings.
  + CVE-2026-14134: Inappropriate implementation in Autofill.
  + CVE-2026-14135: Insufficient validation of untrusted input in Network.
  + CVE-2026-14136: Incorrect security UI in Chrome for iOS.
  + CVE-2026-14137: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-14138: Inappropriate implementation in WebAppInstalls.
  + CVE-2026-14139: Inappropriate implementation in TabStrip.
  + CVE-2026-14140: Insufficient validation of untrusted input in Input.
  + CVE-2026-14141: Incorrect security UI in Document Picture-in-Picture.
  + CVE-2026-14142: Inappropriate implementation in Extensions.
  + CVE-2026-14143: Incorrect security UI in Passwords.
  + CVE-2026-14144: Incorrect security UI in Views.
  + CVE-2026-14145: Inappropriate implementation in CSS.
  + CVE-2026-14146: Inappropriate implementation in CSS.
  + CVE-2026-14147: Inappropriate implementation in CSS.
  + CVE-2026-14148: Type Confusion in CSS.
  + CVE-2026-14149: Use after free in Audio.
  + CVE-2026-14150: Insufficient validation of untrusted input in Speech.
  + CVE-2026-14151: Inappropriate implementation in AI.
  + CVE-2026-14152: Out of bounds write in ANGLE.
  + CVE-2026-14153: Inappropriate implementation in Glic.
  + CVE-2026-14154: Inappropriate implementation in DevTools.
  + CVE-2026-14155: Insufficient policy enforcement in StorageAccessAPI.
  + CVE-2026-14156: Policy bypass in StorageAccessAPI.
  + CVE-2026-14381: Incorrect security UI in WebAppInstalls.
  + CVE-2026-14382: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-14383: Inappropriate implementation in V8.
  + CVE-2026-14384: Out of bounds read in ANGLE.
  + CVE-2026-14385: Heap buffer overflow in ANGLE.
  + CVE-2026-14386: Out of bounds read in ANGLE.
  + CVE-2026-14387: Integer overflow in Skia.
  + CVE-2026-14388: Out of bounds read in ANGLE.
  + CVE-2026-14389: Integer overflow in Skia.
  + CVE-2026-14390: Use after free in ANGLE.
  + CVE-2026-14391: Integer overflow in ANGLE.
  + CVE-2026-14392: Out of bounds write in Tint.
  + CVE-2026-14393: Use after free in V8.
  + CVE-2026-14394: Use after free in V8.
  + CVE-2026-14395: Out of bounds write in V8.
  + CVE-2026-14396: Out of bounds read in ANGLE.
  + CVE-2026-14397: Out of bounds write in ANGLE.
  + CVE-2026-14398: Use after free in ANGLE.
  + CVE-2026-14399: Uninitialized Use in Dawn.
  + CVE-2026-14400: Out of bounds write in ANGLE.
  + CVE-2026-14401: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-14402: Uninitialized Use in ANGLE.
  + CVE-2026-14403: Use after free in V8.
  + CVE-2026-14404: Inappropriate implementation in PDFium.
  + CVE-2026-14405: Uninitialized Use in V8.
  + CVE-2026-14406: Out of bounds read in V8.
  + CVE-2026-14407: Inappropriate implementation in V8.
  + CVE-2026-14408: Uninitialized Use in Dawn.
  + CVE-2026-14409: Inappropriate implementation in V8.
  + CVE-2026-14410: Inappropriate implementation in Skia.
  + CVE-2026-14411: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-14412: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-14413: Uninitialized Use in ANGLE.
  + CVE-2026-14414: Insufficient validation of untrusted input in Skia.
  + CVE-2026-14415: Inappropriate implementation in V8.
  + CVE-2026-14416: Out of bounds read in Dawn.
  + CVE-2026-14417: Use after free in Dawn.
  + CVE-2026-14418: Uninitialized Use in ANGLE.
  + CVE-2026-14419: Use after free in Skia.
  + CVE-2026-14420: Out of bounds read and write in Dawn.
  + CVE-2026-14421: Uninitialized Use in Dawn.
  + CVE-2026-14422: Out of bounds read and write in Tint.
  + CVE-2026-14423: Type Confusion in Tint.
  + CVE-2026-14424: Use after free in Dawn.
  + CVE-2026-14425: Use after free in ANGLE.
  + CVE-2026-14426: Use after free in V8.
  + CVE-2026-14427: Heap buffer overflow in Skia.
  + CVE-2026-14428: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-14429: Insufficient validation of untrusted input in Skia.
  + CVE-2026-14430: Integer overflow in V8.
  + CVE-2026-14431: Type Confusion in V8.
  + CVE-2026-14432: Use after free in V8.
  + CVE-2026-15107: Use after free in IndexedDB.
  + CVE-2026-15108: Integer overflow in Extensions API.
  + CVE-2026-15109: Uninitialized Use in ANGLE.
  + CVE-2026-15110: Use after free in Extensions.
  + CVE-2026-15111: Use after free in Views.
  + CVE-2026-15112: Use after free in Ozone.
  + CVE-2026-15113: Use after free in Autofill.
  + CVE-2026-15114: Out of bounds read and write in Codecs.
  + CVE-2026-15115: Insufficient validation
    of untrusted input in WebAppInstalls.
  + CVE-2026-15116: Use after free in Actor.
  + CVE-2026-15117: Use after free in Payments.
  + CVE-2026-15118: Use after free in Input.
  + CVE-2026-15119: Inappropriate implementation in GetUserMedia.
  + CVE-2026-15120: Use after free in Core.
  + CVE-2026-15121: Use after free in WebRTC.
  + CVE-2026-15122: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-15123: Insufficient data validation in DOM.
  + CVE-2026-15124: Insufficient policy enforcement in Passwords.
  + CVE-2026-15125: Inappropriate implementation in Forms.
  + CVE-2026-15126: Use after free in Forms.
  + CVE-2026-15127: Inappropriate implementation in WebGL.
  + CVE-2026-15128: Inappropriate implementation in Forms.
  + CVE-2026-15129: Use after free in Views.
  + CVE-2026-15130: Insufficient policy enforcement in Navigation.
  + CVE-2026-15131: Insufficient data validation in Navigation.
  + CVE-2026-15132: Uninitialized Use in V8.
  + CVE-2026-15133: Use after free in InterestGroups.
  + CVE-2026-15764: Use after free in Ozone.
  + CVE-2026-15765: Use after free in Ozone.
  + CVE-2026-15766: Uninitialized Use in Skia.
  + CVE-2026-15767: Heap buffer overflow in libyuv.
  + CVE-2026-15768: Insufficient policy enforcement in HTML-in-Canvas.
  + CVE-2026-15769: Insufficient validation of
    untrusted input in Linux Toolkit Theming.
  + CVE-2026-15770: Uninitialized Use in V8.
  + CVE-2026-15771: Insufficient validation of untrusted input in Media.
  + CVE-2026-15772: Use after free in GPU.
  + CVE-2026-15773: Use after free in Core.
  + CVE-2026-15774: Use after free in Skia.
  + CVE-2026-15775: Insufficient policy enforcement in V8.
  + CVE-2026-15776: Type Confusion in V8.
  + CVE-2026-15777: Use after free in UI.
  + CVE-2026-15778: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-15899: Use after free in CameraCapture.
  + CVE-2026-15900: Use after free in GPU.
  + CVE-2026-15901: Use after free in Network.
  + CVE-2026-15902: Use after free in Cast.
  + CVE-2026-15903: Out of bounds read and write in V8.
  + CVE-2026-15904: Use after free in Ozone.
  + CVE-2026-15905: Use after free in Aura.
  + CVE-2026-16413: Out of bounds write in ANGLE.
  + CVE-2026-16414: Insufficient validation of untrusted input in Chromecast.
  + CVE-2026-16415: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-16416: Integer overflow in Chromecast.
  + CVE-2026-16417: Uninitialized Use in Skia.
  + CVE-2026-16418: Stack buffer overflow in V8.
  + CVE-2026-16419: Out of bounds read and write in ANGLE.
  + CVE-2026-16420: Type Confusion in WebAudio.
  + CVE-2026-16421: Inappropriate implementation in WebAudio.
  + CVE-2026-16422: Insufficient validation of untrusted input in Certificate.
  + CVE-2026-16423: Use after free in UI.
  + CVE-2026-16424: Use after free in GPU.
  + CVE-2026-16804: Use after free in Input.
  + CVE-2026-16805: Use after free in Blink.
  + CVE-2026-16806: Use after free in WebMCP.
  + CVE-2026-16807: Out of bounds write in Codecs.
  + CVE-2026-17650: Use after free in Compositing.
  + CVE-2026-17651: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-17652: Use after free in Views.
  + CVE-2026-17653: Use after free in Skia.
  + CVE-2026-17654: Race in Updater.
  + CVE-2026-17655: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-17656: Use after free in Ozone.
  + CVE-2026-17657: Use after free in Navigation.
  + CVE-2026-17658: Use after free in V8.
  + CVE-2026-17659: Inappropriate implementation in SiteIsolation.
  + CVE-2026-17660: Insufficient validation of untrusted input in Network.
  + CVE-2026-17661: Use after free in Loader.
  + CVE-2026-17662: Insufficient policy enforcement in Prefetch.
  + CVE-2026-17663: Insufficient validation of untrusted input in GPU.
  + CVE-2026-17664: Insufficient validation of untrusted input in Loader.
  + CVE-2026-17665: Use after free in V8.
  + CVE-2026-17666: Cryptographic Flaw in Enterprise.
  + CVE-2026-17667: Uninitialized Use in ANGLE.
  + CVE-2026-17668: Uninitialized Use in ANGLE.
  + CVE-2026-17669: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17670: Use after free in Views.
  + CVE-2026-17671: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-17672: Insufficient validation of untrusted input in Chromecast.
  + CVE-2026-17673: Integer overflow in QUIC.
  + CVE-2026-17674: Inappropriate implementation in HTML.
  + CVE-2026-17675: Out of bounds write in ANGLE.
  + CVE-2026-17676: Inappropriate implementation in ANGLE.
  + CVE-2026-17677: Inappropriate implementation in ANGLE.
  + CVE-2026-17678: Out of bounds read in ANGLE.
  + CVE-2026-17679: Insufficient validation
    of untrusted input in Print Preview.
  + CVE-2026-17680: Heap buffer overflow in Color.
  + CVE-2026-17681: Insufficient validation
    of untrusted input in Web Authentication.
  + CVE-2026-17682: Integer overflow in ANGLE.
  + CVE-2026-17683: Inappropriate implementation in ANGLE.
  + CVE-2026-17684: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-17685: Use after free in Autofill.
  + CVE-2026-17686: Insufficient validation of untrusted input in Passwords.
  + CVE-2026-17687: Type Confusion in ANGLE.
  + CVE-2026-17688: Use after free in Input.
  + CVE-2026-17689: Uninitialized Use in ANGLE.
  + CVE-2026-17690: Insufficient validation of untrusted input in PDF.
  + CVE-2026-17691: Out of bounds write in ANGLE.
  + CVE-2026-17692: Use after free in DataTransfer.
  + CVE-2026-17693: Inappropriate implementation in FileSystem.
  + CVE-2026-17694: Use after free in DOM.
  + CVE-2026-17695: Inappropriate implementation in ANGLE.
  + CVE-2026-17696: Side-channel information leakage in Media.
  + CVE-2026-17697: Type Confusion in ANGLE.
  + CVE-2026-17698: Insufficient validation of untrusted input in UI.
  + CVE-2026-17699: Use after free in Views.
  + CVE-2026-17700: Insufficient validation of untrusted input in Actor.
  + CVE-2026-17701: Out of bounds read in ANGLE.
  + CVE-2026-17702: Inappropriate implementation in Skia.
  + CVE-2026-17703: Policy bypass in Chrome for iOS.
  + CVE-2026-17704: Use after free in ANGLE.
  + CVE-2026-17705: Integer overflow in libxml.
  + CVE-2026-17706: Insufficient validation of untrusted input in Media.
  + CVE-2026-17707: Uninitialized Use in Media.
  + CVE-2026-17708: Use after free in Audio.
  + CVE-2026-17709: Race in Downloads.
  + CVE-2026-17710: Inappropriate implementation in MHTML.
  + CVE-2026-17711: Race in Downloads.
  + CVE-2026-17712: Race in Skia.
  + CVE-2026-17713: Insufficient validation
    of untrusted input in Accessibility.
  + CVE-2026-17714: Uninitialized Use in ANGLE.
  + CVE-2026-17715: Inappropriate implementation in Passwords.
  + CVE-2026-17716: Use after free in Updater.
  + CVE-2026-17717: Integer overflow in ANGLE.
  + CVE-2026-17718: Use after free in ANGLE.
  + CVE-2026-17719: Use after free in Input.
  + CVE-2026-17720: Insufficient policy enforcement in Passwords.
  + CVE-2026-17721: Out of bounds write in ANGLE.
  + CVE-2026-17722: Object lifecycle issue in WebView.
  + CVE-2026-17723: Use after free in Media.
  + CVE-2026-17724: Race in Chrome for iOS.
  + CVE-2026-17725: Type Confusion in V8.
  + CVE-2026-17726: Integer overflow in WebGL.
  + CVE-2026-17727: Out of bounds write in WebGL.
  + CVE-2026-17728: Inappropriate implementation in Extensions.
  + CVE-2026-17729: Use after free in V8.
  + CVE-2026-17730: Side-channel information leakage in Autofill.
  + CVE-2026-17731: Inappropriate implementation in Autofill.
  + CVE-2026-17732: Inappropriate implementation in SVG.
  + CVE-2026-17733: Inappropriate implementation in QUIC.
  + CVE-2026-17734: Inappropriate implementation in Autofill.
  + CVE-2026-17735: Insufficient validation of untrusted input in BFCache.
  + CVE-2026-17736: Insufficient validation of untrusted input in WebView.
  + CVE-2026-17737: Use after free in Bluetooth.
  + CVE-2026-17738: Insufficient validation of untrusted input in Payments.
  + CVE-2026-17739: Insufficient policy enforcement in Extensions.
  + CVE-2026-17740: Uninitialized Use in ANGLE.
  + CVE-2026-17741: Insufficient validation of untrusted input in WebView.
  + CVE-2026-17742: Insufficient policy enforcement in Payments.
  + CVE-2026-17743: Insufficient policy enforcement in ControlledFrame.
  + CVE-2026-17744: Inappropriate implementation in File Input.
  + CVE-2026-17745: Out of bounds read in Skia.
  + CVE-2026-17746: Use after free in GPU.
  + CVE-2026-17747: Insufficient validation of untrusted input in Payments.
  + CVE-2026-17748: Inappropriate implementation in Extensions.
  + CVE-2026-17749: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-17750: Use after free in ANGLE.
  + CVE-2026-17751: Inappropriate implementation in AdFilter.
  + CVE-2026-17752: Use after free in Views.
  + CVE-2026-17753: Inappropriate implementation in Autofill.
  + CVE-2026-17754: Inappropriate implementation in Blink.
  + CVE-2026-17755: Incorrect security UI in Extensions.
  + CVE-2026-17756: Insufficient policy enforcement in Presentation.
  + CVE-2026-17757: Uninitialized Use in Skia.
  + CVE-2026-17758: Heap buffer overflow in Dawn.
  + CVE-2026-17759: Uninitialized Use in Codecs.
  + CVE-2026-17760: Side-channel information leakage in NoStatePrefetch.
  + CVE-2026-17761: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-17762: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17763: Inappropriate implementation in GPU.
  + CVE-2026-17764: Inappropriate implementation in FedCM.
  + CVE-2026-17765: Inappropriate implementation in WebProtect.
  + CVE-2026-17766: Insufficient validation of untrusted input in Clipboard.
  + CVE-2026-17767: Insufficient validation of untrusted input in WebView.
  + CVE-2026-17768: Insufficient validation of untrusted input in WebSockets.
  + CVE-2026-17769: Insufficient validation of untrusted input in Cast.
  + CVE-2026-17770: Out of bounds read in Media.
  + CVE-2026-17771: Uninitialized Use in Skia.
  + CVE-2026-17772: Out of bounds read in WebGL.
  + CVE-2026-17773: Insufficient validation of untrusted input in Cast.
  + CVE-2026-17774: Insufficient validation of untrusted input in Variations.
  + CVE-2026-17775: Inappropriate implementation in PresentationAPI.
  + CVE-2026-17776: Policy bypass in Receiver.
  + CVE-2026-17777: Inappropriate implementation in Autofill.
  + CVE-2026-17778: Use after free in Extensions.
  + CVE-2026-17779: Inappropriate implementation in Site Isolation.
  + CVE-2026-17780: Inappropriate implementation in Isolated Web Apps.
  + CVE-2026-17781: Inappropriate implementation in Extensions.
  + CVE-2026-17782: Incorrect security UI in Chrome for iOS.
  + CVE-2026-17783: Inappropriate implementation in Loader.
  + CVE-2026-17784: Use after free in Audio.
  + CVE-2026-17785: Uninitialized Use in ANGLE.
  + CVE-2026-17786: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17787: Inappropriate implementation in DevTools.
  + CVE-2026-17788: Inappropriate implementation in Blink.
  + CVE-2026-17789: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-17790: Uninitialized Use in ANGLE.
  + CVE-2026-17791: Insufficient validation of untrusted input in Payments.
  + CVE-2026-17792: Inappropriate implementation in Credential Management.
  + CVE-2026-17793: Inappropriate implementation in Messages.
  + CVE-2026-17794: Insufficient validation of untrusted input in Mobile.
  + CVE-2026-17795: Insufficient validation
    of untrusted input in GetUserMedia.
  + CVE-2026-17796: Side-channel information leakage in WebXR.
  + CVE-2026-17797: Inappropriate implementation in CSS.
  + CVE-2026-17798: Inappropriate implementation in Cast.
  + CVE-2026-17799: Insufficient validation
    of untrusted input in Safe Browsing.
  + CVE-2026-17800: Side-channel information leakage in MediaRecording.
  + CVE-2026-17801: Out of bounds memory access in ANGLE.
  + CVE-2026-17802: Side-channel information leakage in GPU.
  + CVE-2026-17803: Insufficient validation
    of untrusted input in Save to Drive.
  + CVE-2026-17804: Use after free in Media.
  + CVE-2026-17805: Insufficient policy enforcement in Glic.
  + CVE-2026-17806: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-17807: Use after free in V8.
  + CVE-2026-17808: Uninitialized Use in WebGL.
  + CVE-2026-17809: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-17810: Uninitialized Use in Dawn.
  + CVE-2026-17811: Use after free in ANGLE.
  + CVE-2026-17812: Inappropriate implementation in DigitalCredentials.
  + CVE-2026-17813: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-17814: Insufficient validation
    of untrusted input in Chrome for iOS.
  + CVE-2026-17815: Insufficient policy enforcement in GuestView.
  + CVE-2026-17816: Inappropriate implementation in Speech.
  + CVE-2026-17817: Inappropriate implementation in ReportingAndNEL.
  + CVE-2026-17818: Inappropriate implementation in Network.
  + CVE-2026-17819: Inappropriate implementation in WebAppInstalls.
  + CVE-2026-17820: Insufficient policy enforcement in Autofill.
  + CVE-2026-17821: Insufficient policy enforcement in Extensions.
  + CVE-2026-17822: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17823: Insufficient policy enforcement in WebXR.
  + CVE-2026-17824: Insufficient policy enforcement in ServiceWorker.
  + CVE-2026-17825: Insufficient policy enforcement in Passwords.
  + CVE-2026-17826: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17827: Inappropriate implementation in CSS.
  + CVE-2026-17828: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17829: Insufficient policy enforcement in Passwords.
  + CVE-2026-17830: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17831: Insufficient validation of untrusted input in Passwords.
  + CVE-2026-17832: Use after free in ANGLE.
  + CVE-2026-17833: Inappropriate implementation in Passwords.
  + CVE-2026-17834: Inappropriate implementation in Passwords.
  + CVE-2026-17835: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17836: Use after free in V8.
  + CVE-2026-17837: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17838: Incorrect security UI in Chrome for iOS.
  + CVE-2026-17839: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17840: Incorrect security UI in Passwords.
  + CVE-2026-17841: Race in Chrome for iOS.
  + CVE-2026-17842: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17843: Inappropriate implementation in CSS.
  + CVE-2026-17844: Insufficient validation of untrusted input in Cast.
  + CVE-2026-17845: Inappropriate implementation in CSS.
  + CVE-2026-17846: Inappropriate implementation in Media.
  + CVE-2026-17847: Insufficient validation of untrusted input in ANGLE.
  + CVE-2026-17848: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-17849: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17850: Inappropriate implementation in Permissions.
  + CVE-2026-17851: Side-channel information leakage in Autofill.
  + CVE-2026-17852: Inappropriate implementation in Media Router.
  + CVE-2026-17853: Inappropriate implementation in DevTools.
  + CVE-2026-17854: Insufficient policy enforcement in WebMCP.
  + CVE-2026-17855: Race in DevTools.
  + CVE-2026-17856: Inappropriate implementation in Network.
  + CVE-2026-17857: Inappropriate implementation in Network.
  + CVE-2026-17858: Uninitialized Use in WebNN.
  + CVE-2026-17859: Side-channel information leakage in Favicons.
  + CVE-2026-17860: Insufficient validation of untrusted input in Mobile.
  + CVE-2026-17861: Insufficient validation of untrusted input in Updater.
  + CVE-2026-17862: Use after free in Tracing.
  + CVE-2026-17863: Inappropriate implementation in Browser.
  + CVE-2026-17864: Inappropriate implementation in Updater.
  + CVE-2026-17865: Inappropriate implementation in Crypto.
  + CVE-2026-17866: Type Confusion in Tab.
  + CVE-2026-17867: Insufficient validation of untrusted input in Dawn.
  + CVE-2026-17868: Insufficient policy enforcement in USB.
  + CVE-2026-17869: Out of bounds read in WebXR.
  + CVE-2026-17870: Insufficient validation of untrusted input in Cast.
  + CVE-2026-17871: Inappropriate implementation in Passwords.
  + CVE-2026-17872: Cryptographic Flaw in WebAppInstalls.
  + CVE-2026-17873: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-17874: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17875: Use after free in PDFium.
  + CVE-2026-17876: Inappropriate implementation in Payments.
  + CVE-2026-17877: Inappropriate implementation in Chromoting.
  + CVE-2026-17878: Inappropriate implementation in CSS.
  + CVE-2026-17879: Inappropriate implementation in Autofill.
  + CVE-2026-17880: Inappropriate implementation in Autofill.
  + CVE-2026-17881: Use after free in WebXR.
  + CVE-2026-17882: Policy bypass in Extensions.
  + CVE-2026-17883: Inappropriate implementation in Headless.
  + CVE-2026-17884: Object lifecycle issue in WebRTC.
  + CVE-2026-17885: Inappropriate implementation in Paint.
  + CVE-2026-17886: Use after free in Enterprise.
  + CVE-2026-17887: Use after free in TabStrip.
  + CVE-2026-17888: Insufficient validation of untrusted input in WebUI.
  + CVE-2026-17889: Uninitialized Use in WebXR.
  + CVE-2026-17890: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17891: Use after free in ANGLE.
  + CVE-2026-17892: Inappropriate implementation in WebXR.
  + CVE-2026-17893: Insufficient validation of untrusted input in Updater.
  + CVE-2026-17894: Use after free in Views.
  + CVE-2026-17895: Inappropriate implementation in DataTransfer.
  + CVE-2026-17896: Use after free in DevTools.
  + CVE-2026-17897: Inappropriate implementation in ORB.
  + CVE-2026-17898: Use after free in DevTools.
  + CVE-2026-17899: Insufficient policy enforcement in DevTools.
  + CVE-2026-17900: Inappropriate implementation in Enterprise.
  + CVE-2026-17901: Inappropriate implementation in Sharing.
  + CVE-2026-17902: Inappropriate implementation in Editing.
  + CVE-2026-17903: Insufficient policy enforcement in Chromecast.
  + CVE-2026-17904: Insufficient policy enforcement in NFC.
  + CVE-2026-17905: Inappropriate implementation in SurfaceCapture.
  + CVE-2026-17906: Insufficient validation of untrusted input in Bluetooth.
  + CVE-2026-17907: Side-channel information leakage in Network.
  + CVE-2026-17908: Insufficient validation of untrusted input in Printing.
  + CVE-2026-17909: Insufficient validation
    of untrusted input in Isolated Web Apps.
  + CVE-2026-17910: Insufficient policy enforcement in NFC.
  + CVE-2026-17911: Insufficient policy enforcement in SVG.
  + CVE-2026-17912: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17913: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17914: Side-channel information leakage in Skia.
  + CVE-2026-17915: Inappropriate implementation in WebView.
  + CVE-2026-17916: Insufficient policy enforcement in Settings.
  + CVE-2026-17917: Policy bypass in Chrome for iOS.
  + CVE-2026-17918: Use after free in Sync.
  + CVE-2026-17919: Insufficient policy enforcement in Enterprise.
  + CVE-2026-17920: Use after free in V8.
  + CVE-2026-17921: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-17922: Inappropriate implementation in Enterprise.
  + CVE-2026-17923: Policy bypass in Enterprise.
  + CVE-2026-17924: Use after free in DNS.
  + CVE-2026-17925: Inappropriate implementation in Cast.
  + CVE-2026-17926: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17927: Insufficient policy enforcement in DevTools.
  + CVE-2026-17928: Inappropriate implementation in DataTransfer.
  + CVE-2026-17929: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17930: Insufficient validation of untrusted input in Extensions.
  + CVE-2026-17931: Inappropriate implementation in DevTools.
  + CVE-2026-17932: Use after free in DataTransfer.
  + CVE-2026-17933: Inappropriate implementation in DOMStorage.
  + CVE-2026-17934: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-17935: Heap buffer overflow in Codecs.
  + CVE-2026-17936: Inappropriate implementation in DevTools.
  + CVE-2026-17937: Inappropriate implementation in DevTools.
  + CVE-2026-17938: Inappropriate implementation in FullScreen.
  + CVE-2026-17939: Inappropriate implementation in Passwords.
  + CVE-2026-17940: Insufficient validation
    of untrusted input in Picture-in-Picture.
  + CVE-2026-17941: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17942: Side-channel information leakage in SVG.
  + CVE-2026-17943: Inappropriate implementation in Parser.
  + CVE-2026-17944: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17945: Inappropriate implementation in Navigation.
  + CVE-2026-17946: Uninitialized Use in Dawn.
  + CVE-2026-17947: Use after free in WebSockets.
  + CVE-2026-17948: Type Confusion in V8.
  + CVE-2026-17949: Uninitialized Use in GPU.
  + CVE-2026-17950: Policy bypass in Safebrowsing.
  + CVE-2026-17951: Heap buffer overflow in WebRTC.
  + CVE-2026-17952: Inappropriate implementation in V8.
  + CVE-2026-17953: Insufficient policy enforcement in WebView.
  + CVE-2026-17954: Policy bypass in MHTML.
  + CVE-2026-17955: Insufficient validation of untrusted input in Payments.
  + CVE-2026-17956: Inappropriate implementation in Scheduling.
  + CVE-2026-17957: Inappropriate implementation in CORS.
  + CVE-2026-17958: Inappropriate implementation in Views.
  + CVE-2026-17959: Inappropriate implementation in Network.
  + CVE-2026-17960: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17961: Inappropriate implementation in Session.
  + CVE-2026-17962: Inappropriate implementation in Blink.
  + CVE-2026-17963: Inappropriate implementation in SVG.
  + CVE-2026-17964: Incorrect security UI in UI.
  + CVE-2026-17965: Incorrect security UI in Chrome for iOS.
  + CVE-2026-17966: Inappropriate implementation in Views.
  + CVE-2026-17967: Use after free in Chrome for iOS.
  + CVE-2026-17968: Uninitialized Use in WebXR.
  + CVE-2026-17969: Inappropriate implementation in Passwords.
  + CVE-2026-17970: Insufficient validation of untrusted input in Passwords.
  + CVE-2026-17971: Inappropriate implementation in Frame.
  + CVE-2026-17972: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-17973: Inappropriate implementation in Views.
  + CVE-2026-17974: Insufficient policy enforcement in DevTools.
  + CVE-2026-17975: Inappropriate implementation in IME.
  + CVE-2026-17976: Policy bypass in Extensions.
  + CVE-2026-17977: Policy bypass in CSS.
  + CVE-2026-17978: Side-channel information leakage in WebCodecs.
  + CVE-2026-17979: Race in V8.
  + CVE-2026-17980: Inappropriate implementation in UI.
  + CVE-2026-17981: Inappropriate implementation in Blink.
  + CVE-2026-17982: Insufficient validation of untrusted input in Cast.
  + CVE-2026-17983: Incorrect security UI in Global Media Controls.
  + CVE-2026-17984: Inappropriate implementation in Browser.
  + CVE-2026-17985: Insufficient policy enforcement in Speech.
  + CVE-2026-17986: Insufficient policy enforcement in Bluetooth.
  + CVE-2026-17987: Insufficient validation
    of untrusted input in Notifications.
  + CVE-2026-17988: Insufficient validation of untrusted input in Navigation.
  + CVE-2026-17989: Type Confusion in V8.
  + CVE-2026-17990: Insufficient validation of untrusted input in WebAuthn.
  + CVE-2026-17991: Insufficient validation of untrusted input in AI.
  + CVE-2026-17992: Uninitialized Use in Skia.
  + CVE-2026-17993: Race in Updater.
  + CVE-2026-17994: Inappropriate implementation in Media.
  + CVE-2026-17995: Out of bounds read in Dawn.
  + CVE-2026-17996: Inappropriate implementation in Browser.
  + CVE-2026-17997: Inappropriate implementation in Passwords.
  + CVE-2026-17998: Incorrect security UI in Extensions.
  + CVE-2026-17999: Incorrect security UI in PictureInPicture.
  + CVE-2026-18000: Insufficient policy enforcement in USB.
  + CVE-2026-18001: Inappropriate implementation in WebGL.
  + CVE-2026-18002: Insufficient validation of untrusted input in Google Lens.
  + CVE-2026-18003: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-18004: Insufficient policy enforcement in Speech.
  + CVE-2026-18005: Inappropriate implementation in WebXR.
  + CVE-2026-18006: Inappropriate implementation in Google Lens.
  + CVE-2026-18007: Inappropriate implementation in Input.
  + CVE-2026-18008: Inappropriate implementation in Settings.
  + CVE-2026-18009: Insufficient validation of untrusted input in Passwords.
  + CVE-2026-18010: Inappropriate implementation in Passwords.
  + CVE-2026-18011: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-18012: Use after free in PDFium.
  + CVE-2026-18013: Inappropriate implementation in Chrome for iOS.
  + CVE-2026-18014: Insufficient validation of untrusted input in DevTools.
  + CVE-2026-18015: Inappropriate implementation in Tint.
  + CVE-2026-18016: Insufficient policy enforcement in Chrome for iOS.
  + CVE-2026-18017: Use after free in Dawn.
  + CVE-2026-18018: Inappropriate implementation in Updater.
  + CVE-2026-18019: Side-channel information leakage in Media.
  + CVE-2026-19137: Use after free in WebGL.
  + CVE-2026-19138: Heap buffer overflow in CrashReporting.
  + CVE-2026-19139: Race in CredentialProvider.
  + CVE-2026-19140: Use after free in GPU.
  + CVE-2026-19141: Use after free in Resources.
  + CVE-2026-19142: Use after free in Views.
  + CVE-2026-19143: Insufficient validation of untrusted input in WebAPKs.
  + CVE-2026-19144: Use after free in HTML.
  + CVE-2026-19145: Use after free in Translate.
  + CVE-2026-19146: Uninitialized Use in GPU.
  + CVE-2026-19147: Use after free in Aura.
  + CVE-2026-19148: Out of bounds write in GPU.
  + CVE-2026-19149: Use after free in Aura.
  + CVE-2026-19150: Inappropriate implementation in V8.
  + CVE-2026-19151: Use after free in V8.
  + CVE-2026-19152: Inappropriate implementation in Navigation.
  + CVE-2026-19153: Insufficient validation of untrusted input in Workers.
  + CVE-2026-19154: Use after free in Skia.
  + CVE-2026-19155: Use after free in Payments.
  + CVE-2026-19156: Heap buffer overflow in Base.
  + CVE-2026-19157: Out of bounds write in ANGLE.
  + CVE-2026-19158: Use after free in Views.
  + CVE-2026-19159: Use after free in Views.
  + CVE-2026-19160: Uninitialized Use in Skia.
  + CVE-2026-19161: Uninitialized Use in Skia.
  + CVE-2026-19162: Out of bounds write in V8.
  + CVE-2026-19163: Use after free in Media.
  + CVE-2026-19164: Insufficient validation of untrusted input in Codecs.
  + CVE-2026-19165: Use after free in Extensions.
  + CVE-2026-19166: Use after free in Web Authentication.
  + CVE-2026-19167: Integer overflow in GPU.
  + CVE-2026-19168: Inappropriate implementation in V8.
  + CVE-2026-19169: Insufficient validation
    of untrusted input in Contextual Tasks.
  + CVE-2026-19170: Use after free in WebGL.
  + CVE-2026-19171: Use after free in Media.
  + CVE-2026-19172: Use after free in Views.
  + CVE-2026-19173: Out of bounds write in Skia.
  + CVE-2026-19174: Integer overflow in V8.
  + CVE-2026-19175: Use after free in Payments.
  + CVE-2026-19176: Use after free in Skia.
  + CVE-2026-19177: Insufficient validation of untrusted input in UI.
  + CVE-2026-19556: Use after free in V8.
  + CVE-2026-19557: Use after free in TabStrip.
  + CVE-2026-19558: Use after free in Extensions.
  + CVE-2026-19559: Use after free in HTML.
  + CVE-2026-19560: Use after free in Blink.
  + CVE-2026-76017: Use after free in Chromoting.
  + CVE-2026-76018: Privilege elevation in Import.
  + CVE-2026-76019: Incorrect authorization in Workers.
  + CVE-2026-76020: Race condition in V8.
  + CVE-2026-76021: Use after free in DOM.
  + CVE-2026-76022: Buffer overflow in Network.
  + CVE-2026-76023: Improper resource control in Linux Toolkit Theming.
  + CVE-2026-76024: Use after free in MediaStream.
  + CVE-2026-76025: Incorrect authorization in FileSystem.
  + CVE-2026-76026: Origin validation error in Autofill.
  + CVE-2026-76027: Information loss in CacheStorage.
  + CVE-2026-76028: Incorrect authorization in FileSystem.
  + CVE-2026-76029: Improper input validation in Network.
  + CVE-2026-76030: Incorrect authorization in FileSystem.
  + CVE-2026-76031: Incorrect authorization in Input.
  + CVE-2026-76033: Inappropriate implementation in CORS.
  + CVE-2026-76034: Buffer overflow in WebGL.
  + CVE-2026-76035: Inappropriate implementation in Media.
  + CVE-2026-76036: Buffer overflow in Dawn.
  + CVE-2026-76037: Link following in CredentialProvider.
  + CVE-2026-76038: Type confusion in V8.
  + CVE-2026-76039: Incorrect reference resolution in Core.
  + CVE-2026-76040: Use after free in Browser.
  + CVE-2026-76041: Information leak in Skia.
  + CVE-2026-76042: Use of uninitialized resource in GPU.
  + CVE-2026-76043: Incorrect calculation in V8.
  + CVE-2026-76044: Race condition in USB.
  + CVE-2026-76045: Use after free in WebGL.
  + CVE-2026-76046: Buffer overflow in ANGLE.
  + CVE-2026-76047: Type confusion in V8.
  + CVE-2026-78891: Buffer overflow in WebRTC.
  + CVE-2026-78892: Incorrect authorization in Chromoting.
  + CVE-2026-78893: Information leak in QUIC.
  + CVE-2026-78894: Race condition in Payments.
  + CVE-2026-78895: Information leak in Paint.
  + CVE-2026-78896: Information leak in StorageAccessAPI.
  + CVE-2026-78897: Missing authorization in BrowserTag.
  + CVE-2026-78898: Incorrect authorization in Downloads.
  + CVE-2026-78899: Use after free in V8.
  + CVE-2026-78900: Improper input validation in Media.
  + CVE-2026-78901: Race condition in V8.
  + CVE-2026-78903: Incomplete cleanup in SiteIsolation.
  + CVE-2026-78904: Type confusion in ANGLE.
  + CVE-2026-78905: Type confusion in ANGLE.
  + CVE-2026-78906: Race condition in ANGLE.
  + CVE-2026-78907: Incorrect authorization in WebProtect.
  + CVE-2026-78908: Information leak in Canvas.
  + CVE-2026-78909: Use after free in Views.
  + CVE-2026-78910: Buffer overflow in V8.
  + CVE-2026-78911: Incorrect authorization in USB.
  + CVE-2026-78912: UI misrepresentation in Browser.
  + CVE-2026-78913: Use after free in Chromoting.
  + CVE-2026-78914: Uninitialized resource in Skia.
  + CVE-2026-78915: Race condition in Enterprise.
  + CVE-2026-78934: Race condition in ReadAloud.
  + CVE-2026-78935: Use of uninitialized variable in Mobile.
  + CVE-2026-78936: Observable discrepancy in CustomTabs.
  + CVE-2026-78937: Use after free in Search.
  + CVE-2026-78938: Type confusion in V8.
  + CVE-2026-78939: Use after free in Chromecast.
  + CVE-2026-78940: Improper initialization in Network.
  + CVE-2026-78941: Information leak in Core.
  + CVE-2026-78942: Incorrect reference resolution in Loader.
  + CVE-2026-78943: Improper input validation in Editing.
  + CVE-2026-78944: Use after free in DevTools.
  + CVE-2026-78945: Use after free in Views.
  + CVE-2026-78946: Incorrect authorization in Select.
  + CVE-2026-78947: Incomplete cleanup in Chromium.
  + CVE-2026-78948: Buffer overflow in WebGL.
  + CVE-2026-78949: Observable discrepancy in CustomTabs.
  + CVE-2026-78950: Integer overflow in WebRTC.
  + CVE-2026-78951: Use after free in ServiceWorker.
  + CVE-2026-78952: Out of bounds write in Crashpad.
  + CVE-2026-78953: Missing authorization in SiteIsolation.
  + CVE-2026-78954: Incorrect authorization in Extensions.
  + CVE-2026-78955: Observable discrepancy in PerformanceAPIs.
  + CVE-2026-78956: Type confusion in V8.
  + CVE-2026-78957: Information leak in Mobile.
  + CVE-2026-78958: Uninitialized resource in Skia.
  + CVE-2026-78959: Improper handling of case sensitivity in FileSystem.
  + CVE-2026-78960: Information leak in Extensions.
  + CVE-2026-78961: Incorrect authorization in Core.
  + CVE-2026-78962: Uninitialized resource in WebXR.
  + CVE-2026-78963: Improper input validation in Media.
  + CVE-2026-78964: Use after free in Sync.
  + CVE-2026-78965: Uninitialized resource in ANGLE.
  + CVE-2026-78966: Externally controlled reference in QUIC.
  + CVE-2026-78967: Missing authorization in BFCache.
  + CVE-2026-78968: Missing authorization in Core.
  + CVE-2026-78969: Uninitialized resource in Video.
  + CVE-2026-78974: UI misrepresentation in Linux Toolkit Theming.
  + CVE-2026-78975: Incorrect authorization in DOM.
  + CVE-2026-78976: Improper input validation in StorageAccessAPI.
  + CVE-2026-78977: Uninitialized resource in GPU.
  + CVE-2026-78978: Out of bounds read in ANGLE.
  + CVE-2026-78979: Race condition in Core.
  + CVE-2026-78980: Improper input validation in ReaderMode.
  + CVE-2026-78981: Information leak in Mobile.
  + CVE-2026-78983: Use after free in Views.
  + CVE-2026-78984: Uninitialized resource in GPU.
  + CVE-2026-78985: Incorrect reference resolution in FileSystem.
  + CVE-2026-78986: Uninitialized resource in GPU.
  + CVE-2026-78987: Information leak in Canvas.
  + CVE-2026-78989: Out of bounds read in ANGLE.
  + CVE-2026-78990: Use after free in Compositing.
  + CVE-2026-78991: Race condition in WebProtect.
  + CVE-2026-78999: Improper privilege management in Navigation.
  + CVE-2026-79000: Improper input validation
    in DeviceBoundSessionCredentials.
  + CVE-2026-79001: Information leak in Bluetooth.
  + CVE-2026-79002: Incorrect authorization in SiteIsolation.
  + CVE-2026-79003: Incorrect authorization in Device.
  + CVE-2026-79004: Out of bounds read in Media.
  + CVE-2026-79005: Incorrect authorization in StorageAccessAPI.
  + CVE-2026-79006: Protection mechanism failure in HttpsUpgrades.
  + CVE-2026-79007: Uninitialized resource in GPU.
  + CVE-2026-79008: Improper input validation in GPU.
  + CVE-2026-79009: UI misrepresentation in UI.
  + CVE-2026-79010: Operation on a resource
    after expiration or release in Network.
  + CVE-2026-79011: UI misrepresentation in Browser.
  + CVE-2026-79012: Use after free in Safebrowsing.
  + CVE-2026-79013: Improper input validation in Sync.
  + CVE-2026-79014: Race condition in Autofill.
  + CVE-2026-79015: Improper input validation in ServiceWorker.
  + CVE-2026-79016: Observable discrepancy in SVG.
  + CVE-2026-79017: Race condition in Extensions.
  + CVE-2026-79018: Information leak in FoldableAPIs.
  + CVE-2026-79019: Out of bounds write in ANGLE.
  + CVE-2026-79020: Out of bounds read in Skia.
  + CVE-2026-79021: Missing authorization in InterestGroups.
  + CVE-2026-79022: UI misrepresentation in Transactions Platform.
  + CVE-2026-79023: Incorrect authorization in Editing.
  + CVE-2026-79024: Information leak in ServiceWorker.
  + CVE-2026-79025: Improper input validation in Workers.
  + CVE-2026-79026: Use after free in Extensions.
  + CVE-2026-79027: Use after free in WebRTC.
  + CVE-2026-79028: Observable discrepancy in Network.
  + CVE-2026-79030: Observable discrepancy in Autofill.
  + CVE-2026-79031: Improper resource exposure in Preload.
  + CVE-2026-79032: Improper input validation in Network.
  + CVE-2026-79033: Insufficient control flow management in DevTools.
  + CVE-2026-79034: Information leak in CORS.
  + CVE-2026-79038: Incorrect authorization in WebProtect.
  + CVE-2026-79039: Use after free in Mobile.
  + CVE-2026-79040: Uninitialized resource in GPU.
  + CVE-2026-79041: Missing authorization in Browser.
  + CVE-2026-79042: Missing authorization in Payments.
  + CVE-2026-79043: Out of bounds write in ANGLE.
  + CVE-2026-79044: Missing authorization in WebAppInstalls.
  + CVE-2026-79045: Type confusion in V8.
  + CVE-2026-79046: Race condition in Permissions.
  + CVE-2026-79047: Use after free in Views.
  + CVE-2026-79048: Out of bounds write in ANGLE.
  + CVE-2026-79049: Incorrect reference resolution in Passwords.
  + CVE-2026-79050: Incorrect authorization in Network.
  + CVE-2026-79051: Incorrect authorization in Loader.
  + CVE-2026-79052: Use after free in Aura.
  + CVE-2026-79053: Missing authorization in Lighthouse.
  + CVE-2026-79054: Use after free in Chromecast.
  + CVE-2026-79055: Information leak in Sharing.
  + CVE-2026-79056: Use after free in ServiceWorker.
  + CVE-2026-79057: Race condition in Start.
  + CVE-2026-79058: Missing authorization in Passwords.
  + CVE-2026-79059: Information leak in BFCache.
  + CVE-2026-79060: Incorrect authorization in StorageAccessAPI.
  + CVE-2026-79064: Use after free in Network.
  + CVE-2026-79065: Improper input validation in Network.
  + CVE-2026-79066: Improper input validation in Navigation.
  + CVE-2026-79067: Missing authorization in Network.
  + CVE-2026-79068: Improper resource exposure in StreamsAPI.
  + CVE-2026-79069: Memory corruption in Tint.
  + CVE-2026-79070: Incorrect reference resolution in Cache.
  + CVE-2026-79071: Race condition in GPU.
  + CVE-2026-79072: Improper state validation in Performance.
  + CVE-2026-79073: Improper state validation in Parser.
  + CVE-2026-79074: Information leak in Network.
  + CVE-2026-79075: Information leak in Geolocation.
  + CVE-2026-79076: Improper input validation in Sync.
  + CVE-2026-79077: Incorrect authorization in WebProtect.
  + CVE-2026-79078: Use after free in FedCM.
  + CVE-2026-79082: Incorrect authorization in Transactions Platform.
  + CVE-2026-79083: Improper enforcement of behavioral workflow in Media.
  + CVE-2026-79084: Inadequate encryption strength in Notifications.
  + CVE-2026-79085: Missing authorization in Network.
  + CVE-2026-79086: Missing authorization in CustomTabs.
  + CVE-2026-79087: Injection in Chrome Tabs.
  + CVE-2026-79088: Incorrect authorization in FileSystem.
  + CVE-2026-79089: Race condition in Transactions Platform.
  + CVE-2026-79090: Improper privilege management in Actor.
  + CVE-2026-79091: Use after free in Bluetooth.
  + CVE-2026-79093: Incorrect authorization in Paint.
  + CVE-2026-79094: Race condition in Workers.
  + CVE-2026-79095: Information leak in Payments.
  + CVE-2026-79097: Use after free in V8.
  + CVE-2026-79098: UI misrepresentation in PermissionElement.
  + CVE-2026-79099: Missing authorization in Network.
  + CVE-2026-79103: Incorrect reference resolution in Speech.
  + CVE-2026-79104: Missing authorization in Sensor.
  + CVE-2026-79105: Improper input validation in Mobile.
  + CVE-2026-79106: Improper input validation in Input.
  + CVE-2026-79107: Incorrect authorization in TabGroups.
  + CVE-2026-79108: UI misrepresentation in Web
    Authentication (Passkeys & Security Keys).
  + CVE-2026-79109: Improper input validation in Printing.
  + CVE-2026-79110: Missing authorization in Preload.
  + CVE-2026-79111: Improper input validation in Dawn.
  + CVE-2026-79112: Out of bounds read in Skia.
  + CVE-2026-79116: Missing authorization in Viz.
  + CVE-2026-79117: Race condition in WebAppInstalls.
  + CVE-2026-79118: Uninitialized resource in ANGLE.
  + CVE-2026-79119: Use after free in PDF.
  + CVE-2026-79120: Uninitialized resource in ANGLE.
  + CVE-2026-79121: Improper input validation in Chromecast.
  + CVE-2026-79122: Information leak in SignIn.
  + CVE-2026-79123: Improper input validation in NTP Footer.
  + CVE-2026-79124: Information leak in Intents.
  + CVE-2026-79125: Information leak in XR.
  + CVE-2026-79126: Incorrect provision of specified functionality in Proxy.
  + CVE-2026-79127: Out of bounds write in ANGLE.
  + CVE-2026-79128: Use after free in Views.
  + CVE-2026-79129: Use after free in Sessions.
  + CVE-2026-79130: Buffer overflow in ANGLE.
  + CVE-2026-79131: Out of bounds write in ANGLE.
  + CVE-2026-79132: Improper input validation in Input.
  + CVE-2026-79133: Incorrect authorization in Forms.
  + CVE-2026-79134: Incorrect authorization in GetUserMedia.
  + CVE-2026-79136: Incorrect authorization in ServiceWorker.
  + CVE-2026-79137: Incorrect authorization in Extensions.
  + CVE-2026-79138: Out of bounds write in ANGLE.
  + CVE-2026-79139: Improper input validation in Media.
  + CVE-2026-79140: Use after free in Views.
  + CVE-2026-79141: Incorrect authorization in Browser.
  + CVE-2026-79142: Buffer overflow in ANGLE.
  + CVE-2026-79143: Incorrect authorization in FileSystem.
  + CVE-2026-79144: Information leak in Skia.
  + CVE-2026-79146: Information leak in CustomTabs.
  + CVE-2026-79147: Information leak in Skia.
  + CVE-2026-79148: Off-by-one error in DevTools.
  + CVE-2026-79149: Use after free in ANGLE.
  + CVE-2026-79150: Use after free in Views.
  + CVE-2026-79151: Improper input validation in Safebrowsing.
  + CVE-2026-79152: Incorrect authorization in CustomTabs.
  + CVE-2026-79154: Missing authorization in DevTools.
  + CVE-2026-79155: Race condition in FileSystem.
  + CVE-2026-79173: UI misrepresentation in WebAppInstalls.
  + CVE-2026-79174: Incorrect authorization in Extensions.
  + CVE-2026-79175: Type confusion in Accessibility.
  + CVE-2026-79176: UI misrepresentation in Extensions.
  + CVE-2026-79177: Incorrect authorization in Media.
  + CVE-2026-79178: Incorrect authorization in Web
    Authentication (Passkeys & Security Keys).
  + CVE-2026-79179: Incorrect authorization in DOM.
  + CVE-2026-79180: UI misrepresentation in CustomTabs.
  + CVE-2026-79181: Observable discrepancy in Glic.
  + CVE-2026-79182: Improper input validation in Media.
  + CVE-2026-79183: Use after free in Accessibility.
  + CVE-2026-79184: Missing authorization in Preload.
  + CVE-2026-79185: Information leak in DOM.
  + CVE-2026-79186: Incorrect authorization in Network.
  + CVE-2026-79187: Use after free in WebRTC.
  + CVE-2026-79188: Out of bounds write in ANGLE.
  + CVE-2026-79189: Out of bounds write in ANGLE.
  + CVE-2026-79190: Incorrect authorization in Extensions.
  + CVE-2026-79191: Incorrect authorization in SiteIsolation.
  + CVE-2026-79192: Improper input validation in Variations.
  + CVE-2026-79193: Information leak in Canvas.
  + CVE-2026-79194: Use after free in Chromoting.
  + CVE-2026-79195: Use after free in Script.
  + CVE-2026-79196: Race condition in Editing.
  + CVE-2026-79197: Use after free in V8.
  + CVE-2026-79198: Use after free in Platform.
  + CVE-2026-79199: Incorrect authorization in Network.
  + CVE-2026-79200: Use after free in Aura.
  + CVE-2026-79201: Improper access control in Workers.
  + CVE-2026-79202: Use after free in Chromecast.
  + CVE-2026-79203: Improper input validation in DevTools.
  + CVE-2026-79204: UI misrepresentation in Input.
  + CVE-2026-79205: Incorrect authorization in Network.
  + CVE-2026-79206: Out of bounds read in FileSystem.
  + CVE-2026-79207: Information leak in Passwords.
  + CVE-2026-79208: Missing authorization in HTTP2.
  + CVE-2026-79209: Type confusion in Animation.
  + CVE-2026-79210: Use after free in Audio.
  + CVE-2026-79211: Incorrect authorization in USB.
  + CVE-2026-79212: Missing authorization in Passwords.
  + CVE-2026-79213: Incorrect authorization in WebAppInstalls.
  + CVE-2026-79214: Improper input validation in Preload.
  + CVE-2026-79215: Integer overflow in WebGL.
  + CVE-2026-79216: Buffer overflow in Blink.
  + CVE-2026-79217: Incorrect authorization in Mobile.
  + CVE-2026-79218: Incorrect authorization in Sandbox.
  + CVE-2026-79219: Use after free in Bluetooth.
  + CVE-2026-79220: Information leak in Network.
  + CVE-2026-79221: Uninitialized resource in Dawn.
  + CVE-2026-79222: Incorrect authorization in CustomTabs.
  + CVE-2026-79223: Integer overflow in Chromium.
  + CVE-2026-79224: Use after free in Chromecast.
  + CVE-2026-79225: Incorrect authorization in Browser.
  + CVE-2026-79226: Improper privilege management in Regional Capabilities.
  + CVE-2026-79227: Type confusion in DevTools.
  + CVE-2026-79228: Incorrect authorization in SiteIsolation.
  + CVE-2026-79229: Uninitialized resource in ANGLE.
  + CVE-2026-79230: Improper input validation in ANGLE.
  + CVE-2026-79231: Buffer overflow in Media.
  + CVE-2026-79232: Use after free in Aura.
  + CVE-2026-79233: UI misrepresentation in CustomTabs.
  + CVE-2026-79234: Injection in CSS.
  + CVE-2026-79235: Use after free in WebGL.
  + CVE-2026-79236: Type confusion in V8.
  + CVE-2026-79237: Incorrect authorization in Navigation.
  + CVE-2026-79238: Incorrect authorization in ServiceWorker.
  + CVE-2026-79239: Out of bounds read in Tint.
  + CVE-2026-79240: Out of bounds write in ANGLE.
  + CVE-2026-79241: Out of bounds read in GPU.
  + CVE-2026-79242: Observable discrepancy in HTML.
  + CVE-2026-79243: Improper input validation in ReadingList.
  + CVE-2026-79244: Use after free in Animation.
  + CVE-2026-79245: Use after free in UI.
  + CVE-2026-79246: Information leak in DataTransfer.
  + CVE-2026-79247: Use after free in Chromoting.
  + CVE-2026-79248: Incorrect authorization in Input.
  + CVE-2026-79249: Code injection in Bisection.
  + CVE-2026-79250: UI misrepresentation in Navigation.
  + CVE-2026-79251: Improper input validation in Network.
  + CVE-2026-79252: Information leak in ServiceWorker.
  + CVE-2026-79253: Improper input validation in Network.
  + CVE-2026-79254: Incorrect reference resolution in CustomTabs.
  + CVE-2026-79255: Improper input validation in WebRTC.
  + CVE-2026-79256: Externally controlled reference in WebView.
  + CVE-2026-79257: Use after free in Views.
  + CVE-2026-79258: Incorrect authorization in WebXR.
  + CVE-2026-79259: Improper input validation in Safebrowsing.
  + CVE-2026-79260: Improper input validation in Cookies.
  + CVE-2026-79261: Incorrect authorization in Controls.
  + CVE-2026-79262: Incorrect authorization in Network.
  + CVE-2026-79263: Race condition in Extensions.
  + CVE-2026-79264: Incorrect reference resolution in Preload.
  + CVE-2026-79265: Incomplete cleanup in GetUserMedia.
  + CVE-2026-79266: Use after free in DevTools.
  + CVE-2026-79267: Race condition in Workers.
  + CVE-2026-79269: Uninitialized resource in ANGLE.
  + CVE-2026-79270: Uninitialized resource in ANGLE.
  + CVE-2026-79271: Information leak in DOM.
  + CVE-2026-79272: Improper input validation in FindInPage.
  + CVE-2026-79273: Incorrect reference resolution in WebView.
  + CVE-2026-79274: Information leak in GPU.
  + CVE-2026-79275: Use after free in ANGLE.
  + CVE-2026-79276: Improper privilege management in FileSystem.
  + CVE-2026-79282: Use after free in ANGLE.
  + CVE-2026-79283: UI misrepresentation in Geometry.
  + CVE-2026-79284: UI misrepresentation in Core.
  + CVE-2026-79285: Uninitialized resource in ANGLE.
  + CVE-2026-79286: Missing authorization in CustomTabs.
  + CVE-2026-79287: Observable discrepancy in Forms.
  + CVE-2026-79288: Improper input validation in Autofill.
  + CVE-2026-79289: Improper control of a
    resource through its lifetime in Workers.
  + CVE-2026-79290: Use after free in Aura.
  + CVE-2026-79291: Information leak in CSS.
  + CVE-2026-79292: Integer overflow in Chromecast.
  + CVE-2026-79293: Information leak in Animation.
  + CVE-2026-82072: Out of bounds read in V8.
  + CVE-2026-84323: Missing authorization in FileSystem.
  + CVE-2026-84324: Use after free in Proxy.
  + CVE-2026-84325: Improper input validation in DataTransfer.
  + CVE-2026-84326: Uninitialized resource in V8.
  + CVE-2026-84327: Incorrect authorization in Autofill.
  + CVE-2026-84328: Missing authorization in FileSystem.
  + CVE-2026-84329: Confused deputy in CredentialProvider.
  + CVE-2026-84330: UI misrepresentation in FullScreen.
  + CVE-2026-84331: Incorrect authorization in Actor.
  + CVE-2026-84332: Incorrect authorization in SiteSettings.
  + CVE-2026-84333: Use after free in Dawn.
  + CVE-2026-84334: Incorrect authorization in Chromoting.
  + CVE-2026-84335: Incorrect authorization in TabStrip.
  + CVE-2026-84347: Use after free in WebRTC.
  + CVE-2026-84348: Information leak in MediaCapture.
  + CVE-2026-84349: Use after free in Browser.
  + CVE-2026-84350: Use after free in TabStrip.
  + CVE-2026-84351: Buffer overflow in GPU.
  + CVE-2026-84352: Use after free in WebGL.
  + CVE-2026-84353: Use after free in Shared Tab Groups.
  + CVE-2026-84354: Incorrect authorization in FileSystem.
  + CVE-2026-84355: Incorrect authorization in Navigation.
  + CVE-2026-84356: UI misrepresentation in FullScreen.
  + CVE-2026-84357: Improper input validation in Omnibox.
  + CVE-2026-84358: Improper privilege management in Downloads.
  + CVE-2026-84359: Information leak in Skia.
  + CVE-2026-85042: Use after free in DevTools.
  + CVE-2026-85043: Incomplete cleanup in Network.
  + CVE-2026-85044: Use of released resource in Mobile.
  + CVE-2026-85045: Race condition in V8.
  + CVE-2026-85046: Type confusion in V8.
  + CVE-2026-85047: Improper input validation in Transactions Platform.
  + CVE-2026-85048: Use after free in Compositing.
  + CVE-2026-85049: Use after free in Skia.
  + CVE-2026-85050: Out of bounds write in WebGL.
  + CVE-2026-85051: Type confusion in Compositing.
  + CVE-2026-85052: Out of bounds read in CrashReporting.
  + CVE-2026-85053: Improper resource exposure in CacheStorage.
  + CVE-2026-87429: Missing authorization in ServiceWorker.
  + CVE-2026-87430: Buffer overflow in WebRTC.
  + CVE-2026-87431: Missing authorization in Extensions.
  + CVE-2026-87432: Incorrect authorization in Navigation.
  + CVE-2026-87433: Race condition in FileAPI.
  + CVE-2026-87434: Missing authorization in CORS.
  + CVE-2026-87435: Information leak in ControlledFrame.
  + CVE-2026-87436: Incomplete cleanup in Browser.
  + CVE-2026-87437: Information leak in Frames.
  + CVE-2026-87438: Out of bounds write in WebGL.
  + CVE-2026-87439: Information leak in ServiceWorker.
  + CVE-2026-87440: Out of bounds read in Media.
  + CVE-2026-87441: Missing authorization in Downloads.
  + CVE-2026-87442: Confused deputy in Prerender.
  + CVE-2026-87443: Missing authorization in Actor.
  + CVE-2026-87444: Memory corruption in Codecs.
  + CVE-2026-87445: UI misrepresentation in Session.
  + CVE-2026-87446: Incomplete cleanup in Extensions.
  + CVE-2026-87447: Incorrect authorization in Network.
  + CVE-2026-87448: Use after free in DevTools.
  + CVE-2026-87449: Cross-site request
    forgery in DeviceBoundSessionCredentials.
  + CVE-2026-87450: Incorrect authorization in Permissions.
  + CVE-2026-87451: Information leak in Downloads.
  + CVE-2026-87452: Incorrect authorization in GPU.
  + CVE-2026-87453: Confused deputy in BackgroundFetch.
  + CVE-2026-87454: Information leak in Enterprise.
  + CVE-2026-87455: Use after free in Aura.
  + CVE-2026-87456: Uninitialized resource in Media.
  + CVE-2026-87457: Race condition in Updater.
  + CVE-2026-87458: UI misrepresentation in Geometry.
  + CVE-2026-87459: Observable discrepancy in Select.
  + CVE-2026-87460: Use after free in Platform.
  + CVE-2026-87461: Information leak in Core.
  + CVE-2026-87462: UI misrepresentation in FedCM.
  + CVE-2026-87463: Incorrect authorization in Certificate.
  + CVE-2026-87464: Use after free in WebGL.
  + CVE-2026-87465: Incorrect authorization in Downloads.
  + CVE-2026-87466: Incorrect authorization in Workers.
  + CVE-2026-87467: Race condition in Updater.
  + CVE-2026-87468: Incorrect authorization in Isolated.
  + CVE-2026-87469: Improper input validation in Extensions.
  + CVE-2026-87470: Improper quantity validation in Tint.
  + CVE-2026-87471: Incorrect authorization in ServiceWorker.
  + CVE-2026-87472: Improper input validation in FedCM.
  + CVE-2026-87473: Incorrect authorization in FileHandling.
  + CVE-2026-87474: Use after free in Payments.
  + CVE-2026-87475: Missing authorization in Omnibox.
  + CVE-2026-87476: Incorrect authorization in Loader.
  + CVE-2026-87477: Information leak in Core.
  + CVE-2026-87478: Observable discrepancy in Autofill.
  + CVE-2026-87479: Insufficient policy enforcement in Extensions.
  + CVE-2026-87480: Use after free in Printing.
  + CVE-2026-87481: Incorrect authorization in WebView.
  + CVE-2026-87482: Cleartext transmission of sensitive data in HttpsUpgrades.
  + CVE-2026-87483: Incorrect authorization in Browser.
  + CVE-2026-87484: UI misrepresentation in Geometry.
  + CVE-2026-87485: Incorrect authorization in CORS.
  + CVE-2026-87486: Clickjacking in TrustedWebActivities.
  + CVE-2026-87487: Missing authorization in FileSystem.
  + CVE-2026-87488: Use after free in WebGL.
  + CVE-2026-87489: Memory corruption in V8.
  + CVE-2026-87490: Information leak in Transactions Platform.
  + CVE-2026-87491: Out of bounds write in V8.
  + CVE-2026-87492: Incorrect authorization in DevTools.
  + CVE-2026-87493: Missing authorization in FileSystem.
  + CVE-2026-87494: Use after free in Browser.
  + CVE-2026-87495: Information leak in Scroll.
  + CVE-2026-87496: UI misrepresentation in Browser.
  + CVE-2026-87497: Uninitialized resource in Codecs.
  + CVE-2026-87498: Missing authorization in WebUI.
  + CVE-2026-87499: Incorrect authorization in Network.
  + CVE-2026-87500: Improper validation of array index in ANGLE.
  + CVE-2026-87501: UI misrepresentation in Passwords.
  + CVE-2026-87502: Confused deputy in Fullscreen.
  + CVE-2026-87503: Inappropriate implementation in Downloads.
  + CVE-2026-87504: Use after free in Core.
  + CVE-2026-87505: Incorrect authorization in FileSystem.
  + CVE-2026-87506: Privilege elevation in WebUI.
  + CVE-2026-87507: UI misrepresentation in Downloads.
  + CVE-2026-87508: Incorrect authorization in Loader.
  + CVE-2026-87509: Incorrect authorization in Updater.
  + CVE-2026-87510: Improper input validation in FileAPI.
  + CVE-2026-87511: Missing authorization in DevTools.
  + CVE-2026-87512: Use after free in ANGLE.
  + CVE-2026-87513: Missing authorization in ControlledFrame.
  + CVE-2026-87514: Use after free in Views.
  + CVE-2026-87515: Incorrect authorization in FileAPI.
  + CVE-2026-87516: Observable discrepancy in Navigation.
  + CVE-2026-87517: Race condition in Mobile.
  + CVE-2026-87518: Observable discrepancy in Safebrowsing.
  + CVE-2026-87519: Incorrect authorization in Safebrowsing.
  + CVE-2026-87520: Use after free in Dawn.
  + CVE-2026-87521: Information leak in WebMCP.
  + CVE-2026-87522: Missing authorization in WebView.
  + CVE-2026-87523: Race condition in DataTransfer.
  + CVE-2026-87524: Use after free in Core.
  + CVE-2026-87525: Out of bounds read in Chromoting.
  + CVE-2026-87526: Use after free in Passwords.
  + CVE-2026-87527: Buffer overflow in WebGL.
  + CVE-2026-87528: Type confusion in Rust.
  + CVE-2026-87529: Numeric truncation error in Media.
  + CVE-2026-87530: Uncontrolled search path element in CredentialProvider.
  + CVE-2026-87531: Information leak in CORS.
  + CVE-2026-87532: Improper state validation in Safebrowsing.
  + CVE-2026-87533: Use after free in DevTools.
  + CVE-2026-87534: Missing authorization in WebView.
  + CVE-2026-87535: Information loss or omission in Safebrowsing.
  + CVE-2026-87536: Use after free in V8.
  + CVE-2026-87537: Missing authorization in Extensions.
  + CVE-2026-87538: Clickjacking in Input.
  + CVE-2026-87539: Observable discrepancy in Network.
  + CVE-2026-87540: Incorrect authorization in Isolated.
  + CVE-2026-87541: Information leak in Navigation.
  + CVE-2026-87542: Use after free in Input.
  + CVE-2026-87543: Missing authorization in Core.
  + CVE-2026-87544: Incorrect authorization in Extensions.
  + CVE-2026-87545: Information leak in Mobile.
  + CVE-2026-87546: Incorrect type conversion or cast in Safebrowsing.
  + CVE-2026-87547: Incorrect reference resolution in FileSystem.
  + CVE-2026-87548: Improper state validation in Installer.
  + CVE-2026-87549: Incomplete cleanup in Downloads.
  + CVE-2026-87550: Improper encoding or escaping of output in CSS.
  + CVE-2026-87551: Improper certificate validation in CORS.
  + CVE-2026-87552: Missing authorization in TrustedWebActivities.
  + CVE-2026-87553: Improper input validation in SiteIsolation.
  + CVE-2026-87554: Race condition in Chromoting.
  + CVE-2026-87555: Uninitialized resource in GPU.
  + CVE-2026-87556: Missing authorization in Browser.
  + CVE-2026-87557: Missing authorization in LocalNetworkAccess.
  + CVE-2026-87558: Use after free in Payments.
  + CVE-2026-87559: UI misrepresentation in UI.
  + CVE-2026-87560: Missing authorization in Browser.
  + CVE-2026-87561: Incorrect authorization in Web Authentication.
  + CVE-2026-87562: Incorrect reference resolution in Accessibility.
  + CVE-2026-87563: Origin validation error in Paint.
  + CVE-2026-87564: Type confusion in V8.
  + CVE-2026-87565: Information leak in Passwords.
  + CVE-2026-87566: Observable discrepancy in Layout.
  + CVE-2026-87567: UI misrepresentation in UrlFormatting.
  + CVE-2026-87568: Improper input validation in Chromium.
  + CVE-2026-87569: Missing authorization in Views.
  + CVE-2026-87570: Incorrect authorization in SiteIsolation.
  + CVE-2026-87571: Improper certificate validation in Loader.
  + CVE-2026-87572: Injection in DevTools.
  + CVE-2026-87573: Improper input validation in Network.
  + CVE-2026-87574: Information leak in ServiceWorker.
  + CVE-2026-87575: Incorrect authorization in Loader.
  + CVE-2026-87576: Uninitialized resource in GPU.
  + CVE-2026-87577: Incorrect authorization in Isolated.
  + CVE-2026-87578: Use after free in Receiver.
  + CVE-2026-87579: Buffer overflow in WebRTC.
  + CVE-2026-87580: Incorrect authorization in WebAppInstalls.
  + CVE-2026-87581: Use after free in Payments.
  + CVE-2026-87582: Confused deputy in DataTransfer.
  + CVE-2026-87583: UI misrepresentation in Passwords.
  + CVE-2026-87584: Incorrect authorization in WebUI.
  + CVE-2026-87585: Double free in PDFium.
  + CVE-2026-87586: Out of bounds read in ANGLE.
  + CVE-2026-87587: Use after free in V8.
  + CVE-2026-87588: Use after free in Chromecast.
  + CVE-2026-87589: Incorrect authorization in SiteIsolation.
  + CVE-2026-87590: Improper input validation in Passwords.
  + CVE-2026-87591: Incorrect authorization in Extensions.
  + CVE-2026-87592: Out of bounds read in Tint.
  + CVE-2026-87593: Information leak in Editing.
  + CVE-2026-87594: Incorrect authorization in DataTransfer.
  + CVE-2026-87595: Server-side request forgery in Mobile.
  + CVE-2026-87596: Out of bounds read in ANGLE.
  + CVE-2026-87597: UI misrepresentation in CustomTabs.
  + CVE-2026-87598: Incorrect authorization in ServiceWorker.
  + CVE-2026-87599: Improper input validation in Interstitials.
  + CVE-2026-87600: Improper input validation in Safebrowsing.
  + CVE-2026-87601: Race condition in V8.
  + CVE-2026-87602: Out of bounds read in ANGLE.
  + CVE-2026-87603: Missing authorization in FileSystem.
  + CVE-2026-87604: Out of bounds read in ANGLE.
  + CVE-2026-87605: Missing authorization in Contacts.
  + CVE-2026-87606: Missing authorization in SiteIsolation.
  + CVE-2026-87607: Use after free in Device.
  + CVE-2026-87608: Improper certificate validation in FedCM.
  + CVE-2026-87609: Use after free in Sharing.
  + CVE-2026-87610: Incorrect authorization in Omnibox.
  + CVE-2026-87611: Missing authorization in FileSystem.
  + CVE-2026-87612: Type confusion in V8.
  + CVE-2026-87613: Incorrect reference resolution in Extensions.
  + CVE-2026-87614: Incorrect authorization in ServiceWorker.
  + CVE-2026-87615: Race condition in Payments.
  + CVE-2026-87616: Improper initialization in Views.
  + CVE-2026-87617: Use after free in DevTools.
  + CVE-2026-87618: Incorrect reference resolution in Storage.
  + CVE-2026-87619: Observable discrepancy in Prefetch.
  + CVE-2026-87620: Observable discrepancy in SVG.
  + CVE-2026-87621: Out of bounds write in ANGLE.
  + CVE-2026-87622: Missing authorization in FedCM.
  + CVE-2026-87623: Observable discrepancy in DOM.
  + CVE-2026-87624: UI misrepresentation in Passwords.
  + CVE-2026-87625: Use after free in V8.
  + CVE-2026-87626: Incorrect authorization in DeviceBoundSessionCredentials.
  + CVE-2026-87627: Interpretation conflict in Safebrowsing.
  + CVE-2026-87628: Use after free in Cast.
  + CVE-2026-87629: Incorrect authorization in Sources.
  + CVE-2026-87630: Integer overflow in WebRTC.
  + CVE-2026-87631: Missing authorization in DOM.
  + CVE-2026-87632: Cross-site scripting in SanitizerAPI.
  + CVE-2026-87633: Use after free in Views.
  + CVE-2026-87634: Use after free in WebPackaging.
  + CVE-2026-87635: UI misrepresentation in Payments.
  + CVE-2026-87636: Type confusion in XML.
  + CVE-2026-87637: Use after free in Extensions.
  + CVE-2026-87638: Out of bounds write in Media.
  + CVE-2026-87639: Use after free in WebPackaging.
  + CVE-2026-87640: Out of bounds read in WebView.
  + CVE-2026-87641: Race condition in Browser.
  + CVE-2026-87642: Uninitialized resource in WebGL.
  + CVE-2026-87643: Integer overflow in GPU.
  + CVE-2026-87644: Incorrect authorization in Views.
  + CVE-2026-87645: Improper state validation in Safebrowsing.
  + CVE-2026-87646: Use after free in Web Authentication.
  + CVE-2026-87647: Uninitialized resource in GPU.
  + CVE-2026-87648: Use after free in ANGLE.
  + CVE-2026-87649: UI misrepresentation in Downloads.
  + CVE-2026-87650: Out of bounds read in WebGL.
  + CVE-2026-87651: Incorrect authorization in Paint.
  + CVE-2026-87652: Incorrect authorization in PushAPI.
  + CVE-2026-87653: UI misrepresentation in FullScreen.
  + CVE-2026-87654: Buffer overflow in ANGLE.
  + CVE-2026-87655: Clickjacking in Downloads.
  + CVE-2026-87656: Improper state validation in Safebrowsing.
  + CVE-2026-87657: Use after free in V8.
  + CVE-2026-87658: Information leak in Extensions.
  + CVE-2026-91708: Race condition in Network.
  + CVE-2026-91709: Type confusion in ServiceWorker.
  + CVE-2026-91710: Use after free in WebAppInstalls.
  + CVE-2026-91711: Out of bounds write in ServiceWorker.
  + CVE-2026-91712: Race condition in Extensions.
  + CVE-2026-91713: Missing authorization in Browser.
  + CVE-2026-91714: Observable discrepancy in Fonts.
  + CVE-2026-91715: Type confusion in ServiceWorker.
  + CVE-2026-91716: Use after free in Auth.
  + CVE-2026-91717: Missing authorization in Android.
  + CVE-2026-91718: Use after free in Core.
  + CVE-2026-91719: Code injection in XML.
  + CVE-2026-91720: Uninitialized resource in ANGLE.
  + CVE-2026-91721: Use after free in Internals.
  + CVE-2026-91722: Use after free in Input.
  + CVE-2026-91723: Race condition in WebAppInstalls.
  + CVE-2026-91724: Use after free in Input.
  + CVE-2026-91725: Observable discrepancy in CSS.
  + CVE-2026-91726: Out of bounds read in WebGL.
  + CVE-2026-91727: Incorrect reference resolution in Extensions.
  + CVE-2026-91728: Integer overflow in V8.
  + CVE-2026-91729: Use after free in DigitalCredentials.
  + CVE-2026-91730: Incomplete cleanup in GetUserMedia.
  + CVE-2026-91731: Type confusion in Compositing.
  + CVE-2026-91732: Missing authorization in AppManifest.
  + CVE-2026-91733: Improper state validation in Skia.
  + CVE-2026-91734: Incorrect authorization in Core.
  + CVE-2026-91735: Incorrect authorization in WebUI.
  + CVE-2026-91736: Use after free in DOM.
  + CVE-2026-91737: Use after free in PDF.
  + CVE-2026-91738: Improper input validation in ANGLE.
  + CVE-2026-91739: Missing authorization in Transactions Platform.
  + CVE-2026-91740: Uninitialized resource in Skia.
  + CVE-2026-91741: Type confusion in CacheStorage.
  + CVE-2026-91742: Confused deputy in PriceTracking.
  + CVE-2026-91743: Race condition in Core.
  + CVE-2026-91744: Race condition in PlatformIntegration.
  + CVE-2026-91745: Use after free in V8.
  + CVE-2026-91746: Integer overflow in Compositing.
  + CVE-2026-91747: Use after free in Skia.
  + CVE-2026-91748: Race condition in Extensions.
  + CVE-2026-91749: Use after free in Workers.
  + CVE-2026-93372: Buffer overflow in WebGL.
  + CVE-2026-93373: Use after free in Extensions.
  + CVE-2026-93374: Use after free in Dawn.
  + CVE-2026-93375: Incorrect reference resolution in Tracing.
  + CVE-2026-93376: Out of bounds read in DataTransfer.
  + CVE-2026-93377: Type confusion in V8.
  + CVE-2026-93378: Missing authorization in Storage.
  + CVE-2026-93379: Incorrect authorization in ORB.
  + CVE-2026-93380: Race condition in FileSystem.
  + CVE-2026-93381: Buffer overflow in PDFium.
  + CVE-2026-93382: Use after free in PDFium.
  + CVE-2026-93383: Information leak in Permissions.
  + CVE-2026-93384: Server-side request forgery in Omnibox.
  + CVE-2026-93385: Information leak in Paint.
  + CVE-2026-93386: UI misrepresentation in WebAppInstalls.
  + CVE-2026-93387: Improper state validation in Skia.
  + CVE-2026-95274: Improper output encoding in DevTools.
  + CVE-2026-95275: Incorrect reference resolution in MediaStream.
  + CVE-2026-95276: Improper input validation in Themes.
  + CVE-2026-95277: Use after free in Views.
  + CVE-2026-95278: Missing authorization in WakeLock.
  + CVE-2026-95279: UI misrepresentation in Omnibox.
  + CVE-2026-95280: Race condition in V8.
  + CVE-2026-95281: Buffer overflow in ANGLE.
  + CVE-2026-95282: Use after free in Platform.
  + CVE-2026-95283: Buffer overflow in Tint.
  + CVE-2026-95284: Buffer overflow in ANGLE.
  + CVE-2026-95285: Missing authorization in WebView.
  + CVE-2026-95286: Type confusion in Bindings.
  + CVE-2026-95287: Missing authorization in Navigation.
  + CVE-2026-95288: UI misrepresentation in Mobile.
  + CVE-2026-95289: Incorrect authorization in Scroll.
  + CVE-2026-95290: Missing authorization in NFC.
  + CVE-2026-95291: UI misrepresentation in SecurityIndicators.
  + CVE-2026-95292: Incorrect authorization in Safebrowsing.
  + CVE-2026-95293: Uninitialized resource in GPU.
  + CVE-2026-95294: UI misrepresentation in Browser.
  + CVE-2026-95295: Information leak in Mobile.
  + CVE-2026-95296: Missing authorization in Core.
  + CVE-2026-95297: Missing authorization in Contextual Tasks.
  + CVE-2026-95298: Use after free in Browser.
  + CVE-2026-95299: Use after free in GPU.
  + CVE-2026-95300: Missing authorization in DevTools.
  + CVE-2026-95301: Missing authorization in Extensions.
  + CVE-2026-95302: Incorrect authorization in WebAPKs.
  + CVE-2026-95303: Incomplete cleanup in SmartCard.
  + CVE-2026-95304: Out of bounds write in V8.
  + CVE-2026-95305: UI misrepresentation in Chromoting.
  + CVE-2026-95306: Type confusion in V8.
  + CVE-2026-95307: UI misrepresentation in ExtensionsMenu.
  + CVE-2026-95308: Integer overflow in Metrics.
  + CVE-2026-95309: UI misrepresentation in Mobile.
  + CVE-2026-95310: Use after free in AdFilter.
  + CVE-2026-95311: Free of non-heap memory in Fonts.
  + CVE-2026-95312: Information leak in Passwords.
  + CVE-2026-95313: Use after free in Fullscreen.
  + CVE-2026-95314: Incorrect authorization in HID.
  + CVE-2026-95315: Use after free in Aura.
  + CVE-2026-95316: Unchecked return value in Performance.
  + CVE-2026-95317: Incorrect authorization in MediaCapture.
  + CVE-2026-95318: Buffer overflow in Video.
  + CVE-2026-95319: Use after free in Printing.
  + CVE-2026-95320: Missing authorization in Navigation.
  + CVE-2026-95321: UI misrepresentation in Payments.
  + CVE-2026-95322: Out of bounds write in GPU.
  + CVE-2026-95323: UI misrepresentation in Chromium.
  + CVE-2026-95324: Uninitialized resource in GPU.
  + CVE-2026-95325: Use after free in ANGLE.
  + CVE-2026-95326: Incomplete cleanup in Bluetooth.
  + CVE-2026-95327: Information leak in Networking.
  + CVE-2026-95328: Confused deputy in Mobile.
  + CVE-2026-95329: Out of bounds write in WebGL.
  + CVE-2026-95330: Improper state validation in Downloads.
  + CVE-2026-95331: Out of bounds write in ANGLE.
  + CVE-2026-95332: Use of uninitialized variable in Tint.
  + CVE-2026-95333: Use after free in Metrics.
  + CVE-2026-95334: Incorrect reference resolution in WebProtect.
  + CVE-2026-95335: Use after free in HID.
  + CVE-2026-95336: Information leak in Transactions Platform.
  + CVE-2026-95337: UI misrepresentation in Messages.
  + CVE-2026-95338: Use after free in PDFium.
  + CVE-2026-95339: Use after free in ServiceWorker.
  + CVE-2026-95340: Incorrect authorization in PictureInPicture.
  + CVE-2026-95341: Improper input validation in Desktop.
  + CVE-2026-95342: Missing authorization in V8.
  + CVE-2026-95343: Use after free in WebAudio.
  + CVE-2026-95344: Race condition in DevTools.
  + CVE-2026-95345: Use after free in Actor.
  + CVE-2026-95346: UI misrepresentation in Chromoting.
  + CVE-2026-95347: Use after free in Updater.
  + CVE-2026-95348: Use after free in Bluetooth.
  + CVE-2026-95349: Buffer overflow in WebGL.
  + CVE-2026-95350: Buffer overflow in ANGLE.
  + CVE-2026-95351: Use after free in Views.
  + CVE-2026-95352: Incorrect authorization in DevTools.
  + CVE-2026-95353: Use after free in Bindings.
  + CVE-2026-95354: Use after free in Verifier.
  + CVE-2026-95355: Incorrect authorization in Navigation.
  + CVE-2026-95356: Use after free in WindowDialog.
  + CVE-2026-95357: Out of bounds write in GPU.
  + CVE-2026-95358: Incorrect authorization in Mobile.
  + CVE-2026-95359: Uninitialized resource in GPU.
  + CVE-2026-95360: Race condition in Editing.
  + CVE-2026-95361: Confused deputy in DevTools.
  + CVE-2026-95362: Cross-site request forgery in DevTools.
  + CVE-2026-95363: UI misrepresentation in FileSystem.
  + CVE-2026-95364: Improper input validation in Passwords.
  + CVE-2026-95365: Type confusion in IndexedDB.
  + CVE-2026-95366: Use of released resource in Core.
  + CVE-2026-95367: Information leak in DataTransfer.
  + CVE-2026-95368: Incorrect authorization in DevTools.
  + CVE-2026-95369: Inappropriate implementation in XML.
  + CVE-2026-95370: Inappropriate implementation in NFC.
  + CVE-2026-95371: Missing authorization in Views.
  + CVE-2026-95372: Use after free in Chromecast.
  + CVE-2026-95373: Use after free in DevTools.
  + CVE-2026-95374: Incorrect authorization in Network.
  + CVE-2026-95375: Incorrect authorization in BrowserTag.
  + CVE-2026-95376: Externally controlled reference in DevTools.
  + CVE-2026-95380: Type confusion in V8.
  + CVE-2026-95381: Improper input validation in Printing.
  + CVE-2026-95382: Improper input validation in Auth.
  + CVE-2026-95384: Race condition in Transactions Platform.
  + CVE-2026-95385: Inappropriate implementation in PlatformIntegration.
  + CVE-2026-102299: Type confusion in V8.
  + CVE-2026-102300: Uninitialized resource in WebGPU.
  + CVE-2026-102301: Out of bounds write in GPU.
  + CVE-2026-102302: Buffer overflow in V8.
  + CVE-2026-102303: Uninitialized resource in GPU.
  + CVE-2026-102304: Use after free in Passwords.
  + CVE-2026-102305: UI misrepresentation in SignIn.
  + CVE-2026-102306: Use after free in Bluetooth.
  + CVE-2026-102307: Uninitialized resource in Dawn.
  + CVE-2026-102308: Use after free in Views.
  + CVE-2026-102309: Use after free in FullScreen.
  + CVE-2026-102310: Missing authorization in Payments.
  + CVE-2026-102311: Uninitialized resource in GPU.
  + CVE-2026-102312: UI misrepresentation in Omnibox.
  + CVE-2026-102313: Uninitialized resource in ANGLE.
  + CVE-2026-102314: UI misrepresentation in TabStrip.
  + CVE-2026-102315: Uninitialized resource in Media.
  + CVE-2026-102316: Use after free in Views.
  + CVE-2026-102317: Improper privilege management in Mojo.
  + CVE-2026-102318: Out of bounds read in WebGL.
  + CVE-2026-102319: Uninitialized resource in GPU.
  + CVE-2026-102320: Missing authorization in CORS.
  + CVE-2026-102321: Type confusion in V8.
  + CVE-2026-102322: Incorrect Authorization in SiteIsolation.
  + CVE-2026-102323: Type confusion in V8.
  + CVE-2026-102324: Use after free in PictureInPicture.
  + CVE-2026-102325: Uninitialized resource in Skia.
  + CVE-2026-102326: Type confusion in V8.
  + CVE-2026-102327: Incorrect authorization in WebView.
  + CVE-2026-102328: Type confusion in V8.
  + CVE-2026-102329: Cross-site scripting in WebUI.
  + CVE-2026-102330: Incorrect authorization in SiteIsolation.
  + CVE-2026-102331: Buffer overflow in ANGLE.
  + CVE-2026-103621: Integer overflow in Compositing.
  + CVE-2026-103622: Use after free in SVG.
  + CVE-2026-103623: Use after free in MediaStream.
  + CVE-2026-103624: Use after free in Contextual Tasks.
  + CVE-2026-103625: Type confusion in V8.
  + CVE-2026-103626: Incorrect authorization in FileSystem.
  + CVE-2026-103627: Information leak in SVG.
  + CVE-2026-103628: Out of bounds write in WebGL.
  + CVE-2026-103629: Integer overflow in Skia.
  + CVE-2026-103630: Use after free in FedCM.
  + CVE-2026-103631: Buffer overflow in WebRTC.
  + CVE-2026-105481: Node.js: Guard HTTP agent data without I/O.
  + CVE-2026-105482: Node.js: Reject null bytes in DNS resolve inputs.
  + CVE-2026-105483: Node.js: Correct IP normalization in TLS.
  + CVE-2026-106069: Node.js: Reject non-canonical IP addresses in TLS.
  + CVE-2026-106072: Node.js: Reject non-canonical IP addresses in TLS.
  + CVE-2026-106073: Node.js: Enforce permission checks in realpathSync.
  + CVE-2026-106074: Node.js: Reset random caches across snapshots.
  + CVE-2026-106179: UI misrepresentation in WebAppInstalls.
  + CVE-2026-106180: Observable discrepancy in Animation.
  + CVE-2026-106181: Incorrect reference resolution in DevTools.
  + CVE-2026-106182: UI misrepresentation in Paint.
  + CVE-2026-106183: Missing authorization in Chromoting.
  + CVE-2026-106184: Uninitialized resource in Media.
  + CVE-2026-106185: Improper input validation in Viz.
  + CVE-2026-106186: Uncontrolled search path element in CredentialProvider.
  + CVE-2026-106187: Missing authorization in Permissions.
  + CVE-2026-106188: Confused deputy in SignIn.
  + CVE-2026-106189: Code injection in ReaderMode.
  + CVE-2026-106190: Use after free in Media.
  + CVE-2026-106191: Missing authorization in Actor.
  + CVE-2026-106192: Information leak in Mobile.
  + CVE-2026-106193: Use after free in Parser.
  + CVE-2026-106194: Missing authorization in WebAppInstalls.
  + CVE-2026-106195: Incorrect authorization in Chromoting.
  + CVE-2026-106196: Missing authorization in Navigation.
  + CVE-2026-106197: Use after free in Browser.
  + CVE-2026-106198: Missing authorization in FileSystem.
  + CVE-2026-106199: Incorrect authorization in Actor.
  + CVE-2026-106200: Use after free in Track.
  + CVE-2026-106201: Race condition in V8.
  + CVE-2026-106202: Uninitialized resource in ANGLE.
  + CVE-2026-106203: Incomplete cleanup in Autofill.
  + CVE-2026-106204: Use after free in PDF.
  + CVE-2026-106205: Missing authorization in Passwords.
  + CVE-2026-106206: Improper input validation in Mobile.
  + CVE-2026-106207: Race condition in V8.
  + CVE-2026-106208: Missing authorization in API.
  + CVE-2026-106209: UI misrepresentation in Mobile.
  + CVE-2026-106210: Observable discrepancy in Scroll.
  + CVE-2026-106211: Use after free in TabStrip.
  + CVE-2026-106212: Incorrect authorization in Autofill.
  + CVE-2026-106213: Race condition in WebAudio.
  + CVE-2026-106214: Information leak in Proxy.
  + CVE-2026-106215: Uninitialized resource in ANGLE.
  + CVE-2026-106216: Cross-site request forgery in ReadingList.
  + CVE-2026-106217: Missing authorization in Google Lens.
  + CVE-2026-106220: Information leak in Passwords.
  + CVE-2026-106221: Confused deputy in WebAPKs.
  + CVE-2026-106222: Incorrect authorization in Sync.
  + CVE-2026-106223: Uninitialized resource in GPU.
  + CVE-2026-106224: Missing authorization in Google Lens.
  + CVE-2026-106225: Missing authorization in Autofill.
  + CVE-2026-106226: Improper input validation in Compositing.
  + CVE-2026-106227: Use after free in Core.
  + CVE-2026-106228: Confused deputy in Google Lens.
  + CVE-2026-106229: UI misrepresentation in FileSystem.
  + CVE-2026-106230: Incorrect reference resolution in Offline.
  + CVE-2026-106231: Uninitialized resource in Dawn.
  + CVE-2026-106232: UI misrepresentation in Browser.
  + CVE-2026-106233: Use after free in Metrics.
  + CVE-2026-106234: Use after free in Network.
  + CVE-2026-106235: Use after free in WebAudio.
  + CVE-2026-106236: UI misrepresentation in Chromoting.
  + CVE-2026-106237: Information leak in Permissions.
  + CVE-2026-106238: Race condition in Fonts.
  + CVE-2026-106239: Integer overflow in WebGL.
  + CVE-2026-106240: Type confusion in V8.
  + CVE-2026-106241: Incorrect authorization in Search.
  + CVE-2026-106242: Information leak in Omnibox.
  + CVE-2026-106243: Incomplete cleanup in Proxy Auth.
  + CVE-2026-106244: Incorrect authorization in Permissions.
  + CVE-2026-106245: Uninitialized resource in ANGLE.
  + CVE-2026-106246: Incorrect authorization in Browser.
  + CVE-2026-106247: Buffer overflow in ANGLE.
  + CVE-2026-106248: Use after free in Bindings.
  + CVE-2026-106249: Incorrect authorization in Autofill.
  + CVE-2026-106250: Missing authorization in Actor.
  + CVE-2026-106251: UI misrepresentation in Chromoting.
  + CVE-2026-106252: Incorrect comparison in Fonts.
  + CVE-2026-106253: Incorrect authorization in Extensions.
  + CVE-2026-106254: Information leak in Mobile.
  + CVE-2026-106255: Race condition in V8.
  + CVE-2026-106256: Information leak in Passwords.
  + CVE-2026-106257: Use after free in HTML.
  + CVE-2026-106258: Uninitialized resource in ANGLE.
  + CVE-2026-106259: Incorrect authorization in PermissionElement.
  + CVE-2026-106260: Incorrect authorization in DevTools.
  + CVE-2026-106261: Uninitialized resource in Video.
  + CVE-2026-106262: Incomplete cleanup in GetUserMedia.
  + CVE-2026-106263: Improper input validation in SignIn.
  + CVE-2026-106264: Missing authorization in Web
    Authentication (Passkeys & Security Keys).
  + CVE-2026-106265: UI misrepresentation in File.
  + CVE-2026-106266: Confused deputy in Contextual Tasks.
  + CVE-2026-106267: Missing authorization in Network.
  + CVE-2026-106268: Use after free in WebRTC.
  + CVE-2026-106269: Use after free in CSS.
  + CVE-2026-106270: Incorrect authorization in WebAppInstalls.
  + CVE-2026-106271: Missing authorization in Workers.
  + CVE-2026-106272: UI misrepresentation in Chromoting.
  + CVE-2026-106273: Uninitialized resource in Video.
  + CVE-2026-106274: Incorrect reference resolution in Browser.
  + CVE-2026-106275: Uninitialized resource in GPU.
  + CVE-2026-106276: UI misrepresentation in Payments.
  + CVE-2026-106277: Information leak in Animation.
  + CVE-2026-106278: Use after free in Select.
  + CVE-2026-106279: Incorrect reference resolution in Passwords.
  + CVE-2026-106280: Incorrect authorization in PermissionElement.
  + CVE-2026-106281: Use after free in Tint.
  + CVE-2026-106282: UI misrepresentation in WebOTP.
  + CVE-2026-106283: Use after free in Streaming.
  + CVE-2026-106284: Out of bounds read in Printing.
  + CVE-2026-106285: UI misrepresentation in WebAppInstalls.
  + CVE-2026-106286: Confused deputy in Omnibox.
  + CVE-2026-106287: Information loss in CORS.
  + CVE-2026-106288: Missing authorization in Browser.
  + CVE-2026-106289: Missing authorization in FedCM.
  + CVE-2026-106290: Uninitialized resource in GPU.
  + CVE-2026-106291: Use after free in GarbageCollection.
  + CVE-2026-106292: Buffer overflow in Fonts.
  + CVE-2026-106293: Type confusion in ANGLE.
  + CVE-2026-106294: Incomplete cleanup in Chromoting.
  + CVE-2026-106295: Incorrect authorization in Unbounded Element.
  + CVE-2026-106296: Improper privilege management in UI.
  + CVE-2026-106297: Incorrect authorization in Scheduling.
  + CVE-2026-106298: Use after free in Chrome Tabs.
  + CVE-2026-106299: Improper input validation in WebAudio.
  + CVE-2026-106300: Race condition in CacheStorage.
  + CVE-2026-106301: Confused deputy in Contextual Tasks.
  + CVE-2026-106302: UI misrepresentation in PermissionElement.
  + CVE-2026-106303: Observable discrepancy in Autofill AI.
  + CVE-2026-106304: Out of bounds read in ANGLE.
  + CVE-2026-106305: UI misrepresentation in Mobile.
  + CVE-2026-106306: Incorrect authorization in DevTools.
  + CVE-2026-106307: Incorrect authorization in Network.
  + CVE-2026-106308: Incorrect reference resolution in Autofill.
  + CVE-2026-106309: Incorrect authorization in Selection.
  + CVE-2026-106310: Use of released resource in FontAccess.
  + CVE-2026-106311: Clickjacking in PermissionElement.
  + CVE-2026-106312: Missing authorization in SignIn.
  + CVE-2026-106313: Incorrect authorization in Browser.
  + CVE-2026-106314: Incorrect authorization in Bluetooth.
  + CVE-2026-106315: Use after free in Modularization.
  + CVE-2026-106316: UI misrepresentation in Chromoting.
  + CVE-2026-106317: UI misrepresentation in FullScreen.
  + CVE-2026-106318: Use after free in Media.
  + CVE-2026-106320: Use of released resource in UI.
  + CVE-2026-106321: Information leak in Editing.
  + CVE-2026-106322: Open redirect in AppManifest.
  + CVE-2026-106323: Missing authorization in Chrome for iOS.
  + CVE-2026-106324: Incorrect authorization in WebAppInstalls.
  + CVE-2026-106325: Incorrect reference resolution in Core.
  + CVE-2026-106326: Confused deputy in UI.
  + CVE-2026-106327: Incorrect authorization in Core.
  + CVE-2026-106328: Incorrect authorization in PDF.
  + CVE-2026-106329: Incorrect authorization in FileSystem.
  + CVE-2026-106330: Information leak in Paint.
  + CVE-2026-106331: Improper input validation in Extensions.
  + CVE-2026-106332: Integer overflow in Compositing.
  + CVE-2026-106333: Incorrect authorization in Input.
  + CVE-2026-106334: Information leak in Payments.
  + CVE-2026-106335: Use after free in Media.
  + CVE-2026-106336: Observable discrepancy in Paint.
  + CVE-2026-106337: UI misrepresentation in UI.
  + CVE-2026-106338: UI misrepresentation in PictureInPicture.
  + CVE-2026-106339: Use of released resource in Core.
  + CVE-2026-106340: Missing authorization in CredentialProvider.
  + CVE-2026-106341: Type confusion in V8.
  + CVE-2026-106342: Information leak in Autofill.
  + CVE-2026-106343: Improper state validation in Autofill AI.
  + CVE-2026-106344: Missing authorization in Permissions.
  + CVE-2026-106345: Use of released resource in Session.
  + CVE-2026-106346: Improper state validation in DevTools.
  + CVE-2026-106347: Use after free in Track.
  + CVE-2026-106348: Information leak in Animation.
  + CVE-2026-106349: Use after free in V8.
  + CVE-2026-106350: Incorrect authorization in Browser.
  + CVE-2026-106351: Observable discrepancy in Safebrowsing.
  + CVE-2026-106352: Incorrect authorization in WebProtect.
  + CVE-2026-106353: Improper input validation in Mobile.
  + CVE-2026-106354: Improper resource exposure in Extensions.
  + CVE-2026-106355: Missing authorization in Media.
  + CVE-2026-106356: Clickjacking in EVP.
  + CVE-2026-106357: Use after free in WebRTC.
  + CVE-2026-106358: Use after free in Navigation.
  + CVE-2026-106359: Confused deputy in DeviceBoundSessionCredentials.
  + CVE-2026-106360: Information leak in Payments.
  + CVE-2026-106361: Incorrect provision of specified functionality in Mobile.
  + CVE-2026-106362: Missing authorization in DevTools.
  + CVE-2026-106363: Missing authorization in FullScreen.
  + CVE-2026-106364: Incorrect authorization in Omnibox.
  + CVE-2026-106365: Missing authorization in Animation.
  + CVE-2026-106366: Incomplete cleanup in CustomTabs.
  + CVE-2026-106367: Missing authorization in Mobile.
  + CVE-2026-106368: UI misrepresentation in UI.
  + CVE-2026-106369: Missing authorization in Translate.
  + CVE-2026-106370: Uninitialized resource in GPU.
  + CVE-2026-106371: Incorrect authorization in Transactions Platform.
  + CVE-2026-106372: Incorrect authorization in UI.
  + CVE-2026-106373: Use after free in Fonts.
  + CVE-2026-106374: Type confusion in V8.
  + CVE-2026-106375: Incomplete cleanup in Dawn.
  + CVE-2026-106376: Uninitialized resource in ANGLE.
  + CVE-2026-106377: Race condition in Fonts.
  + CVE-2026-106378: Privilege elevation in Sandbox.
  + CVE-2026-106379: Uninitialized resource in Skia.
  + CVE-2026-106380: UI misrepresentation in UI.
  + CVE-2026-106381: Incorrect authorization in Passwords.
  + CVE-2026-106382: Use after free in Chromecast.
  + CVE-2026-106383: Use after free in Media.
  + CVE-2026-106384: Missing authorization in SiteIsolation.
  + CVE-2026-106385: Race condition in Chromoting.
  + CVE-2026-106386: Uninitialized resource in WebAudio.
  + CVE-2026-106387: Missing authorization in Mobile.
  + CVE-2026-106388: Missing authorization in DataTransfer.
  + CVE-2026-106389: Incorrect authorization in USB.
  + CVE-2026-106390: Incorrect provision of
    specified functionality in SanitizerAPI.
  + CVE-2026-106391: Incorrect authorization in WebShare.
  + CVE-2026-106392: Information leak in WebAudio.
  + CVE-2026-106393: Use after free in Storage.
  + CVE-2026-106394: Incomplete cleanup in Glic.
  + CVE-2026-106395: Uninitialized resource in Dawn.
  + CVE-2026-106396: Improper input validation in Omnibox.
  + CVE-2026-106397: Incorrect authorization in Mobile.
  + CVE-2026-106398: Incorrect authorization in Media.
  + CVE-2026-106399: Out of bounds read in Skia.
  + CVE-2026-106400: Clickjacking in Messages.
  + CVE-2026-106401: Out of bounds write in Media.
  + CVE-2026-106402: Incorrect authorization in Extensions.
  + CVE-2026-106403: Incorrect authorization in Accessibility.
  + CVE-2026-106404: Incorrect authorization in FontAccess.
  + CVE-2026-106405: Race condition in CustomTabs.
  + CVE-2026-106406: Missing authorization in Mobile.
  + CVE-2026-106407: Incorrect authorization in GetUserMedia.
  + CVE-2026-106408: Protection mechanism failure in Mobile.
  + CVE-2026-106409: Incorrect reference resolution in WebAppInstalls.
  + CVE-2026-106410: Missing authorization in Permissions.
  + CVE-2026-106411: Use after free in Parser.
  + CVE-2026-106412: Race condition in Core.
  + CVE-2026-106413: Race condition in Browser.
  + CVE-2026-106414: Improper input validation in Mobile.
  + CVE-2026-106415: Information leak in Enterprise.
  + CVE-2026-106416: Code injection in Extensions.
  + CVE-2026-106417: Integer overflow in Media.
  + CVE-2026-106418: Missing authorization in Network.
  + CVE-2026-106419: Use after free in ANGLE.
  + CVE-2026-106420: Incorrect calculation in API.
  + CVE-2026-106421: Use after free in PDF.
  + CVE-2026-106422: Incorrect authorization in API.
  + CVE-2026-106423: Use after free in Media.
  + CVE-2026-106424: Information leak in Audio.
  + CVE-2026-106425: Missing authorization in BrowserTag.
  + CVE-2026-106426: Race condition in Fonts.
  + CVE-2026-106427: Confused deputy in Mobile.
  + CVE-2026-110136: Use after free in PDF.
  + CVE-2026-110137: Use after free in WebRTC.
  + CVE-2026-110138: Use after free in ShapeDetection.
  + CVE-2026-110139: Use after free in Media.
  + CVE-2026-110140: Type confusion in V8.
  + CVE-2026-110141: Observable discrepancy in Media.
  + CVE-2026-110142: Use after free in FileSystem.
  + CVE-2026-110143: Use of uninitialized variable in ThirdParty lmza_sdk.
  + CVE-2026-110144: Incorrect authorization in Mojo.
  + CVE-2026-110145: Use after free in Passwords.
  + CVE-2026-110146: Information leak in Passwords.
  + CVE-2026-110147: Use after free in PDF.
  + CVE-2026-110148: Use after free in SVG.
  + CVE-2026-110149: Use after free in Browser.
  + CVE-2026-110150: Privilege elevation in Installer.
  + CVE-2026-110151: Use after free in Media.
  + CVE-2026-110152: Buffer overflow in ANGLE.
  + CVE-2026-110153: Use after free in Media.
  + CVE-2026-110154: Use after free in Canvas.
  + CVE-2026-110155: Buffer overflow in PDFium.
  + CVE-2026-110156: Incorrect reference resolution in Extensions.
  + CVE-2026-110157: Use after free in SVG.
  + CVE-2026-110158: Use after free in Passwords.
  + CVE-2026-110159: Incorrect authorization in Updater.
  + CVE-2026-110160: Missing authorization in ReadingMode.
  + CVE-2026-110161: Use after free in Network.
  + CVE-2026-110162: Use after free in Desktop.
  + CVE-2026-110163: Use after free in DOM.
  + CVE-2026-110164: Use after free in DOM.
  + CVE-2026-110165: Use after free in Core.
  + CVE-2026-110166: Buffer overflow in Animation.
  + CVE-2026-110167: Use after free in Media.
  + CVE-2026-110168: Use after free in V8.
  + CVE-2026-110169: Use after free in V8.
  + CVE-2026-110170: Use after free in Bindings.
  + CVE-2026-110171: Use after free in Media.
  + CVE-2026-110172: Use after free in Media.
  + CVE-2026-110913: Memory corruption in DOM.
  + CVE-2026-110914: Memory corruption in Workers.
  + CVE-2026-110915: Use after free in Compositing.
  + CVE-2026-110916: Improper input validation in Desktop.
  + CVE-2026-110917: Memory corruption in SVG.
  + CVE-2026-110918: Memory corruption in Core.
  + CVE-2026-110919: Use after free in V8.
  + CVE-2026-110920: Memory corruption in V8.
  + CVE-2026-110921: Use after free in V8.
  + CVE-2026-110922: Use after free in Prerender.
  + CVE-2026-111497: Node.js: Update Brotli with upstream security fixes.
  + CVE-2026-112992: Observable discrepancy in Canvas.
  + CVE-2026-112993: Missing authorization in Input.
  + CVE-2026-112994: UI misrepresentation in Browser.
  + CVE-2026-112995: Observable discrepancy in Animation.
  + CVE-2026-112996: Incorrect authorization in Loader.
  + CVE-2026-112997: Information leak in CSS.
  + CVE-2026-112998: Use after free in Views.
  + CVE-2026-112999: Incorrect authorization in API.
  + CVE-2026-113000: Information leak in Paint.
  + CVE-2026-113001: Incorrect authorization in Workers.
  + CVE-2026-113002: Incorrect authorization in Transactions Platform.
  + CVE-2026-113003: Memory corruption in HID.
  + CVE-2026-113004: Type confusion in Sync.
  + CVE-2026-113005: Missing authorization in Bluetooth.
  + CVE-2026-113006: Incorrect authorization in Navigation.
  + CVE-2026-113007: Incorrect calculation in Permissions.
  + CVE-2026-113008: Race condition in Transactions Platform.
  + CVE-2026-113009: UI misrepresentation in WindowControlsOverlay.
  + CVE-2026-113010: Incomplete cleanup in Extensions.
  + CVE-2026-113011: Incorrect authorization in CredentialProvider.
  + CVE-2026-113012: Incomplete cleanup in GPU.
  + CVE-2026-113013: Incorrect authorization in DevTools.
  + CVE-2026-113014: Missing authorization in PerformanceAPIs.
  + CVE-2026-113015: Incorrect authorization in Workers.
  + CVE-2026-113016: Race condition in Extensions.
  + CVE-2026-113017: Use after free in Views.
  + CVE-2026-113018: Missing authorization in IME.
  + CVE-2026-113019: Use after free in Turbolev.
  + CVE-2026-113020: Use after free in Date.
  + CVE-2026-113021: Incorrect authorization in WebAppInstalls.
  + CVE-2026-113022: Incorrect authorization in PDFium.
  + CVE-2026-113023: Incorrect authorization in Extensions.
  + CVE-2026-113024: Confused deputy in WebAppInstalls.
  + CVE-2026-113025: UI misrepresentation in Input.
  + CVE-2026-113026: Information loss in PDF.
  + CVE-2026-113027: Type confusion in WebFonts.
  + CVE-2026-113028: Use of uninitialized variable in Media.
  + CVE-2026-113029: Out of bounds write in ANGLE.
  + CVE-2026-113030: Use of uninitialized variable in V8.
  + CVE-2026-113031: Uninitialized resource in Media.
  + CVE-2026-113032: Improper input validation in Omnibox.
  + CVE-2026-113033: Use after free in Streaming.
  + CVE-2026-113034: Incorrect reference resolution in FileSystem.
  + CVE-2026-113035: Missing authorization in API.
  + CVE-2026-113036: Incorrect authorization in HTML.
  + CVE-2026-113037: Use after free in WebSockets.
  + CVE-2026-113038: Race condition in DevTools.
  + CVE-2026-113039: Use after free in Bookmarks.
  + CVE-2026-113040: Use after free in Proxy.
  + CVE-2026-113041: Race condition in Actor.
  + CVE-2026-113042: Incorrect authorization in Extensions.
  + CVE-2026-113043: Use after free in iOSWeb.
  + CVE-2026-113044: Type confusion in V8.
  + CVE-2026-113046: UI misrepresentation in Passwords.
  + CVE-2026-113047: Missing authorization in BrowserTag.
  + CVE-2026-113048: Missing authorization in DevTools.
  + CVE-2026-113049: Information leak in Core.
  + CVE-2026-113050: Incomplete cleanup in HID.
  + CVE-2026-113051: Incorrect authorization in CSS.
  + CVE-2026-113052: Race condition in V8.
  + CVE-2026-113053: Incorrect authorization in Cookies.
  + CVE-2026-113054: Incorrect authorization in SiteIsolation.
  + CVE-2026-113055: UI misrepresentation in FullScreen.
  + CVE-2026-113056: Observable discrepancy in PerformanceAPIs.
  + CVE-2026-113057: Observable discrepancy in ComputePressure.
  + CVE-2026-113058: Missing authorization in WebUI.
  + CVE-2026-113059: Race condition in Sensor.
  + CVE-2026-113060: UI misrepresentation in Bluetooth.
  + CVE-2026-113061: Improper input validation in Chromoting.
  + CVE-2026-113062: Missing authorization in API.
  + CVE-2026-113063: Clickjacking in Chromoting.
  + CVE-2026-113064: Race condition in OptimizationGuide.
  + CVE-2026-113065: Improper input validation in Media.
  + CVE-2026-113066: Type confusion in Fonts.
  + CVE-2026-113067: UI misrepresentation in Chromoting.
  + CVE-2026-113068: UI misrepresentation in Input.
  + CVE-2026-113069: Missing authorization in Compositing.
  + CVE-2026-113070: Use after free in GetUserMedia.
  + CVE-2026-113071: Use of insufficiently random values in Notifications.
  + CVE-2026-113072: Use after free in CSS.
  + CVE-2026-113073: Incomplete cleanup in Browser.
  + CVE-2026-113074: Incorrect authorization in Media.
  + CVE-2026-113075: Origin validation error in DevTools.
  + CVE-2026-113076: Race condition in Toolbar.
  + CVE-2026-113077: Incorrect authorization in Core.
  + CVE-2026-113078: Race condition in Compositing.
  + CVE-2026-113079: UI misrepresentation in SiteIsolation.
  + CVE-2026-113080: UI misrepresentation in WebAppInstalls.
  + CVE-2026-113081: Use after free in Compositing.
  + CVE-2026-113082: Integer overflow in ANGLE.
  + CVE-2026-113083: Missing authorization in Actor.
  + CVE-2026-113084: Incorrect authorization in Permissions.
  + CVE-2026-113085: Information leak in Media.
  + CVE-2026-113086: Use after free in Input.
  + CVE-2026-113087: Use after free in Actor.
  + CVE-2026-113088: UI misrepresentation in Mobile.
  + CVE-2026-113089: Incorrect authorization in PrintPreview.
  + CVE-2026-113090: UI misrepresentation in Interstitials.
  + CVE-2026-113091: Information leak in PerformanceAPIs.
  + CVE-2026-113092: Missing authorization in Passwords.
  + CVE-2026-113093: Use after free in DisplayLocking.
  + CVE-2026-113094: Inappropriate implementation in API.
  + CVE-2026-113095: Use after free in Focus.
  + CVE-2026-113096: UI misrepresentation in Text.
  + CVE-2026-113097: Missing authorization in FileSystem.
  + CVE-2026-113098: Type confusion in CacheStorage.
  + CVE-2026-113099: Confused deputy in Omnibox.
  + CVE-2026-113100: Use of uninitialized variable in Audio.
  + CVE-2026-113101: Incorrect authorization in SiteIsolation.
  + CVE-2026-113102: Incorrect reference resolution in FileSystem.
  + CVE-2026-113103: Race condition in WebProtect.
  + CVE-2026-113104: Use after free in Frames.
  + CVE-2026-113105: Incorrect authorization in Extensions.
  + CVE-2026-113106: Type confusion in Skia.
  + CVE-2026-113107: Missing authorization in Media.
  + CVE-2026-113108: Information loss in Script.
  + CVE-2026-113109: Incorrect authorization in API.
  + CVE-2026-113110: Missing authorization in ShadowDOM.
  + CVE-2026-113111: Improper input validation in Compositing.
  + CVE-2026-113112: Race condition in Extensions.
  + CVE-2026-113113: Incorrect authorization in Extensions.
  + CVE-2026-113114: Incorrect authorization in SignIn.
  + CVE-2026-113115: Race condition in Transactions Platform.
  + CVE-2026-113116: Missing authorization in DevTools.
  + CVE-2026-113117: Out of bounds read in ANGLE.
  + CVE-2026-113118: Confused deputy in Extensions.
  + CVE-2026-113119: Improper certificate validation in Network.
  + CVE-2026-113120: Use of uninitialized variable in Media.
  + CVE-2026-113121: Use of released resource in ContextMenu.
  + CVE-2026-113122: Incorrect authorization in Loader.
  + CVE-2026-113123: Uninitialized resource in GPU.
  + CVE-2026-113124: Improper input validation in DataTransfer.
  + CVE-2026-113125: Missing authorization in DevTools.
  + CVE-2026-113126: Improper resource exposure in PolicyContainer.
  + CVE-2026-113127: Confused deputy in Browser.
  + CVE-2026-113128: Information leak in Animation.
  + CVE-2026-113129: Incorrect authorization in Extensions.
  + CVE-2026-113130: Incorrect authorization in Actor.
  + CVE-2026-113131: Incorrect authorization in Bluetooth.
  + CVE-2026-113132: Incorrect authorization in DevTools.
  + CVE-2026-113133: Use after free in PlatformIntegration.
  + CVE-2026-113134: Out of bounds read in ANGLE.
  + CVE-2026-113135: Use after free in PictureInPicture.
  + CVE-2026-113136: Race condition in DevTools.
  + CVE-2026-113137: Missing authorization in Extensions.
  + CVE-2026-113138: UI misrepresentation in WebAppInstalls.
  + CVE-2026-113139: Incorrect authorization in Autofill.
  + CVE-2026-113140: Uninitialized resource in ANGLE.
  + CVE-2026-113141: Race condition in Transactions Platform.
  + CVE-2026-113142: Incorrect authorization in Extensions.
  + CVE-2026-113143: Uninitialized resource in ANGLE.
  + CVE-2026-113144: Missing authorization in Speech.
  + CVE-2026-113145: UI misrepresentation in Messages.
  + CVE-2026-113146: Incorrect authorization in PerformanceAPIs.
  + CVE-2026-113147: Improper input validation in WebShare.
  + CVE-2026-113148: Incorrect authorization in WebUI.
  + CVE-2026-113149: UI misrepresentation in FullScreen.
  + CVE-2026-113150: Race condition in Bindings.
  + CVE-2026-113151: Missing authorization in Actor.
  + CVE-2026-113152: Confused deputy in SignIn.
  + CVE-2026-113153: Missing authorization in SiteIsolation.
  + CVE-2026-113154: Use after free in Canvas.
  + CVE-2026-113155: Missing authorization in Glic.
  + CVE-2026-113156: UI misrepresentation in Messages.
  + CVE-2026-113157: Uninitialized resource in ANGLE.
  + CVE-2026-113158: Use after free in Streaming.
  + CVE-2026-113159: Incorrect reference resolution in DevTools.
  + CVE-2026-113160: Out of bounds write in Turbolev.
  + CVE-2026-113161: Use after free in WebRTC.
  + CVE-2026-113162: Use after free in Actor.
  + CVE-2026-113163: Buffer overflow in WebGL.
  + CVE-2026-113164: Race condition in Voice.
  + CVE-2026-113165: Inappropriate implementation in Core.
  + CVE-2026-113166: Improper input validation in History.
  + CVE-2026-113167: Observable discrepancy in Network.
  + CVE-2026-113168: Incomplete cleanup in Permissions.
  + CVE-2026-113169: UI misrepresentation in WebAppInstalls.
  + CVE-2026-113170: UI misrepresentation in Autofill.
  + CVE-2026-113171: UI misrepresentation in Prompts.
  + CVE-2026-113172: Missing authorization in ServiceWorker.
  + CVE-2026-113173: UI misrepresentation in UI.
  + CVE-2026-113174: Missing authorization in Extensions.
  + CVE-2026-113175: Improper input validation in FileSystem.
  + CVE-2026-113176: Information leak in Omnibox.
  + CVE-2026-113177: Incorrect authorization in FileSystem.
  + CVE-2026-113178: Missing authorization in Views.
  + CVE-2026-113179: Missing authorization in Paint.
  + CVE-2026-113180: Information leak in ContentCapture.
  + CVE-2026-113181: Use after free in Navigation.
  + CVE-2026-113182: UI misrepresentation in Passwords.
  + CVE-2026-113183: Incorrect authorization in FedCM.
  + CVE-2026-113184: Missing authorization in Scheduling.
  + CVE-2026-113185: Incorrect authorization in Extensions.
  + CVE-2026-113186: Missing authorization in DevTools.
  + CVE-2026-113187: Missing authorization in DOM.
  + CVE-2026-113188: Uninitialized resource in GPU.
  + CVE-2026-113189: Improper input validation in Core.
  + CVE-2026-113190: Confused deputy in ServiceWorker.
  + CVE-2026-113191: UI misrepresentation in Internals.
  + CVE-2026-113192: Type confusion in V8.
  + CVE-2026-113193: Type confusion in V8.
  + CVE-2026-113194: Improper input validation in Core.
  + CVE-2026-113195: Improper input validation in Downloads.
  + CVE-2026-113196: Race condition in Mobile.
  + CVE-2026-113197: Observable discrepancy in Forms.
  + CVE-2026-113198: Missing authorization in Extensions.
  + CVE-2026-113199: UI misrepresentation in Payments.
  + CVE-2026-113200: Uninitialized resource in ANGLE.
  + CVE-2026-113201: Information leak in Google Lens.
  + CVE-2026-113202: Confused deputy in BrowserTag.
  + CVE-2026-113203: Observable discrepancy in CSS.
  + CVE-2026-113204: UI misrepresentation in TrustedWebActivities.
  + CVE-2026-113205: Insufficient verification
    of data authenticity in Variations.
  + CVE-2026-113206: UI misrepresentation in Omnibox.
  + CVE-2026-113207: Incorrect authorization in SiteIsolation.
  + CVE-2026-113208: Information leak in ContextualSearch.
  + CVE-2026-113209: Incorrect authorization in Navigation.
  + CVE-2026-113210: Uninitialized resource in ANGLE.
  + CVE-2026-113211: Incorrect authorization in ServiceWorker.
  + CVE-2026-113212: Use after free in PDF.
  + CVE-2026-113213: Injection in DevTools.
  + CVE-2026-113214: Incorrect authorization in FullScreen.
  + CVE-2026-113215: Missing authorization in Extensions.
  + CVE-2026-113216: Use of released resource in Navigation.
  + CVE-2026-113217: Use after free in WebAppInstalls.
  + CVE-2026-113218: Race condition in DataTransfer.
  + CVE-2026-113219: Missing authorization in Contacts.
  + CVE-2026-113220: Missing authorization in Extensions.
  + CVE-2026-113221: Privilege elevation in Google Lens.
  + CVE-2026-113222: Missing authorization in V8.
  + CVE-2026-113223: Incorrect reference resolution in DevTools.
  + CVE-2026-113224: UI misrepresentation in WebAppInstalls.
  + CVE-2026-113225: Use after free in Browser.
  + CVE-2026-113226: UI misrepresentation in Model.
  + CVE-2026-113227: Missing authorization in Editing.
  + CVE-2026-113228: Incorrect authorization in Network.
  + CVE-2026-113229: Improper signature verification in Loader.
  + CVE-2026-113230: UI misrepresentation in Browser.
  + CVE-2026-113231: Missing authorization in Extensions.
  + CVE-2026-113232: Use after free in Search.
  + CVE-2026-113233: Race condition in Core.
  + CVE-2026-113235: Missing authorization in Passwords.
  + CVE-2026-113236: Improper input validation in Navigation.
  + CVE-2026-113237: Race condition in Chromoting.
  + CVE-2026-113238: Information loss in CustomTabs.
  + CVE-2026-113239: Race condition in SiteIsolation.
  + CVE-2026-113240: Missing authorization in Chromecast.
  + CVE-2026-113241: UI misrepresentation in Toolbar.
  + CVE-2026-113242: Uninitialized resource in ANGLE.
  + CVE-2026-113243: Information leak in DOM.
  + CVE-2026-113244: Missing authorization in UI.
  + CVE-2026-113245: Missing authorization in DevTools.
  + CVE-2026-113246: Missing authorization in iOSWebView.
  + CVE-2026-113247: Confused deputy in DevTools.
  + CVE-2026-113248: Use after free in FileSystem.
  + CVE-2026-113249: Missing authorization in Mobile.
  + CVE-2026-113250: Integer overflow in ANGLE.
  + CVE-2026-113251: Improper input validation in PDF.
  + CVE-2026-113252: Uninitialized resource in ANGLE.
  + CVE-2026-113253: Incorrect authorization in Canvas.
  + CVE-2026-113254: Incorrect authorization in DevTools.
  + CVE-2026-113255: Use after free in CustomTabs.
  + CVE-2026-113256: Improper privilege management in Permissions.
  + CVE-2026-113257: Use after free in Media.
  + CVE-2026-113258: Use after free in Chromoting.
  + CVE-2026-113259: Missing authorization in Frames.
  + CVE-2026-113260: Improper state validation in Core.
  + CVE-2026-113261: Improper input validation in WebAppInstalls.
  + CVE-2026-113262: Incorrect authorization in Extensions.
  + CVE-2026-113263: Missing authorization in Core.
  + CVE-2026-113264: Incorrect authorization in Extensions.
  + CVE-2026-113265: Missing authorization in BFCache.
  + CVE-2026-113266: Out of bounds read in ANGLE.
  + CVE-2026-113267: Uninitialized resource in Video.
  + CVE-2026-113268: Information leak in Navigation.
  + CVE-2026-113269: Missing authorization in BrowserTag.
  + CVE-2026-113270: Missing authorization in Internals.
  + CVE-2026-113271: Use after free in Accessibility.
  + CVE-2026-113272: Incorrect authorization in Extensions.
  + CVE-2026-113273: Buffer overflow in ANGLE.
  + CVE-2026-113274: Cross-site scripting in ReadingMode.
  + CVE-2026-113275: Missing authorization in API.
  + CVE-2026-113276: Missing authorization in Passwords.
  + CVE-2026-113277: Information leak in CustomTabs.
  + CVE-2026-113278: UI misrepresentation in Extensions.
  + CVE-2026-113279: Use after free in Accessibility.
  + CVE-2026-113280: Use after free in Paint.
  + CVE-2026-113281: Missing authorization in SiteIsolation.
  + CVE-2026-113282: Race condition in Views.
  + CVE-2026-113283: Improper privilege management in CredentialProvider.
  + CVE-2026-113284: Use after free in XML.
  + CVE-2026-113285: Uninitialized resource in ANGLE.
  + CVE-2026-113286: Missing authorization in Google Lens.
  + CVE-2026-113287: Incorrect authorization in Prompts.
  + CVE-2026-113288: Information leak in Core.
  + CVE-2026-113289: Incorrect authorization in PerformanceAPIs.
  + CVE-2026-113290: Missing authorization in Input.
  + CVE-2026-113291: UI misrepresentation in FullScreen.
  + CVE-2026-113292: UI misrepresentation in Omnibox.
  + CVE-2026-113293: Out of bounds write in ANGLE.
  + CVE-2026-113294: Incorrect authorization in Loader.
  + CVE-2026-113295: Use after free in ANGLE.
  + CVE-2026-113296: Missing authorization in Actor.
  + CVE-2026-113297: UI misrepresentation in Ozone.
  + CVE-2026-113298: UI misrepresentation in Transactions Platform.
  + CVE-2026-113299: Incorrect authorization in WebProtect.
  + CVE-2026-113300: Observable discrepancy in Forms.
  + CVE-2026-113301: Confused deputy in WebAppInstalls.
  + CVE-2026-113302: Missing authorization in Extensions.
  + CVE-2026-113303: Use after free in WebRTC.
  + CVE-2026-113304: Uninitialized resource in GPU.
  + CVE-2026-113305: Use after free in Privacy.
  + CVE-2026-113306: Improper input validation in Network.
  + CVE-2026-113307: UI misrepresentation in Extensions.
  + CVE-2026-113308: Inappropriate implementation in Core.
  + CVE-2026-113309: Use after free in Media.
  + CVE-2026-113310: Use after free in Bluetooth.
  + CVE-2026-113311: Race condition in ServiceWorker.
  + CVE-2026-113312: UI misrepresentation in Autofill.
  + CVE-2026-113313: Incorrect authorization in DevTools.
  + CVE-2026-113314: Observable discrepancy in Media.
  + CVE-2026-113315: Uninitialized resource in ANGLE.
  + CVE-2026-113316: Use after free in Views.
  + CVE-2026-113317: Use after free in Accessibility.
  + CVE-2026-113318: Use after free in ServiceWorker.
  + CVE-2026-113319: Missing authorization in Accessibility.
  + CVE-2026-113320: UI misrepresentation in Navigation.
  + CVE-2026-113321: Missing authorization in Extensions.
  + CVE-2026-113322: Uninitialized resource in Dawn.
  + CVE-2026-113323: UI misrepresentation in Chrome for iOS.
  + CVE-2026-113324: Uninitialized resource in GPU.
  + CVE-2026-113325: Missing authorization in SignIn.
  + CVE-2026-113326: Improper input validation in Core.
  + CVE-2026-113327: Missing authorization in Chromecast.
  + CVE-2026-113328: Improper resource exposure in Privacy.
  + CVE-2026-113329: Race condition in Installer.
  + CVE-2026-113330: Incorrect authorization in CustomTabs.
  + CVE-2026-113331: Observable discrepancy in Controls.
  + CVE-2026-113332: Uninitialized resource in GPU.
  + CVE-2026-113333: Race condition in Extensions.
  + CVE-2026-113334: Buffer overflow in ANGLE.
  + CVE-2026-113335: Race condition in Extensions.
  + CVE-2026-113336: Use after free in Compositing.
  + CVE-2026-113337: Use after free in Scroll.
  + CVE-2026-113338: Use after free in Turbolev.
  + CVE-2026-113339: Use after free in SVG.
  + CVE-2026-113340: Uninitialized resource in ANGLE.
  + CVE-2026-113341: Use after free in Skia.
  + CVE-2026-113342: Privilege elevation in Network.
  + CVE-2026-113343: Incorrect authorization in Sandbox.
  + CVE-2026-113344: Improper state validation in Performance.
  + CVE-2026-118304: Use after free in SVG.
  + CVE-2026-118305: Type confusion in Turbolev.
  + CVE-2026-118306: Use after free in FileSystem.
  + CVE-2026-118307: Use after free in Paint.
  + CVE-2026-118308: Use after free in SVG.
  + CVE-2026-118309: Incorrect reference resolution in UI.
  + CVE-2026-118310: Use after free in Views.
  + CVE-2026-118311: Use after free in Media.
  + CVE-2026-118312: Observable discrepancy in Paint.
  + CVE-2026-118313: Out of bounds write in Video.
  + CVE-2026-118314: Incorrect reference resolution in UI.
  + CVE-2026-118315: Type confusion in SVG.
  + CVE-2026-118316: Use after free in V8.
  + CVE-2026-118317: Use after free in HTML.
  + CVE-2026-118318: Buffer overflow in V8.
  + CVE-2026-118319: Integer overflow in Skia.
  + CVE-2026-118320: Race condition in V8.
  + CVE-2026-118321: Use after free in Core.
  + CVE-2026-118322: Uninitialized resource in ANGLE.
  + CVE-2026-118327: Incorrect authorization in Media.
  + CVE-2026-118328: Out of bounds read in WebRTC.
  + CVE-2026-118329: Uninitialized resource in ANGLE.
  + CVE-2026-118330: Use after free in Browser.
  + CVE-2026-118331: Use after free in FileAPI.
  + CVE-2026-118332: Use after free in Compositing.
  + CVE-2026-118333: Buffer overflow in Video.
  + CVE-2026-118334: Use after free in ImageCapture.
  + CVE-2026-118335: Out of bounds write in Metrics.
  + CVE-2026-118336: Race condition in Headless.
  + CVE-2026-118337: Use after free in Forms.
  + CVE-2026-118338: Observable discrepancy in Animation.
  + CVE-2026-118339: Use after free in Animation.
  + CVE-2026-118340: Integer overflow in Skia.
  + CVE-2026-118341: Use after free in Modularization.
  + CVE-2026-118342: Use after free in Editing.
  + CVE-2026-118343: Use after free in ReadingList.
  + CVE-2026-118344: Use after free in Layout.
  + CVE-2026-118345: Buffer overflow in PDFium.
  + CVE-2026-118346: Out of bounds read in Compositing.
  + CVE-2026-118347: Use after free in FileSystem.
  + CVE-2026-118348: Integer overflow in Skia.
  + CVE-2026-118349: Use after free in Payments.
  + CVE-2026-118350: Type confusion in Turbolev.
  + CVE-2026-118351: Use after free in Skia.
  + CVE-2026-118352: Use after free in Cache.
  + CVE-2026-118353: Missing authorization in Paint.
  + CVE-2026-118354: Uninitialized resource in Skia.
  + CVE-2026-118355: Use after free in Command.
  + CVE-2026-118356: Use after free in WTF.
  + CVE-2026-118357: Use after free in FileSystem.
  + CVE-2026-118358: Use after free in WebAudio.
  + CVE-2026-118359: Use after free in V8.
  + CVE-2026-119260: Use after free in Frames.
  + CVE-2026-119261: Buffer overflow in Skia.
  + CVE-2026-119262: Out of bounds write in V8.
  + CVE-2026-119263: Use after free in GarbageCollection.
  + CVE-2026-119264: Use after free in Dawn.
  + CVE-2026-119265: Incorrect reference resolution in Quota.
  + CVE-2026-119266: Incorrect reference resolution in Quota.
  + CVE-2026-119267: Use after free in DOM.
  + CVE-2026-119268: Use after free in Editing.
  + CVE-2026-119269: Incorrect authorization in Blink.
  + CVE-2026-119270: Incorrect reference resolution in CacheStorage.
  + CVE-2026-119271: Uninitialized resource in Skia.
  + CVE-2026-119272: Incorrect authorization in FileSystem.
  + CVE-2026-120930: Incorrect authorization in Blink.
  + CVE-2026-120931: Out of bounds write in WebGL.
  + CVE-2026-123828: Node.js: Prevent ALTSVC buffer overflow in HTTP/2.
  + CVE-2026-123829: Node.js: Enforce permissions for recursive fs.watch.
  + CVE-2026-123862: Node.js: Handle zlib params callbacks after destroy.
  + CVE-2026-123863: Node.js: Release headers when removing HTTP/2 streams.
  + CVE-2026-123864: Node.js: Prevent nested TLS/HTTP parser execution.
  + CVE-2026-123865: Node.js: Detect abandoned HTTP/2 streams.
  + CVE-2026-123866: Node.js: Retain buffers
    until HTTP/2 socket writes finish.
  + CVE-2026-123867: Node.js: Apply the CA
    from SNI contexts without a certificate.
  + CVE-2026-123868: Node.js: Account for
    retained HTTP/2 data in memory limits.
  + CVE-2026-123871: Node.js: Redact proxy credentials in HTTP error messages.
  + CVE-2026-123872: Node.js: Preserve mTLS session and SNI isolation.
  + CVE-2026-123873: Node.js: Check heap snapshot destination permissions.
  + CVE-2026-123874: Node.js: Retain HTTP/2 streams during pending writes.
  + CVE-2026-123875: Node.js: Handle cancelled HTTP/2 stream writes safely.
  + CVE-2026-123877: Node.js: Isolate HTTPS agent TLS policy keys.
  + CVE-2026-126051: Node.js: Prevent remotely reachable TLS server crashes.

* Fri Nov 27 2026 Grant Makyan <karonus@altlinux.org> 42.10.1-alt2
- Fix FTBFS with GN 0.2629 by preserving legacy include checking.
- Fix FTBFS with Rust and LLD using different LLVM versions.

* Fri Aug 28 2026 Grant Makyan <karonus@altlinux.org> 42.10.1-alt1
- 42.4.0 -> 42.10.1.

* Mon Jul 27 2026 Grant Makyan <karonus@altlinux.org> 42.4.0-alt3
- Vendor unpacked Node.js dependencies.

* Mon Jul 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 42.4.0-alt2
- Fix the build on glibc without the SYS_SECCOMP enumerator (p11).
- Require npm at build time explicitly to make builds reproducible.

* Fri Jun 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 42.4.0-alt1
- First build for ALT.
