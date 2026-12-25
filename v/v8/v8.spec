%define soname 15.5
%define _unpackaged_files_terminate_build 1
%set_verify_elf_method lint=relaxed

Name: v8
Version: 15.5.35.25
Release: alt2

Summary: Google V8 JavaScript engine
License: BSD-3-Clause and Apache-2.0 and Unicode-3.0 and Zlib and MIT
Group: Development/Other
Url: https://v8.dev/
Vcs: https://github.com/v8/v8.git
ExcludeArch: i586

Source0: %name-%version.tar
Source1: vendor.tar

Patch0: 0001-build-use-the-system-Python-and-Ninja.patch
Patch1: 0002-headers-detect-the-generated-v8-gn.h-automatically.patch
Patch2: 0003-cppgc-include-the-build-configuration-before-the-GCI.patch
Patch3: 0004-build-support-Linux-only-V8.patch
Patch4: 0005-build-use-system-third-party-libraries.patch
Patch5: 0006-build-use-system-googletest-headers-in-testing.patch
Patch6: 0007-build-use-the-system-zlib-header.patch
Patch7: 0008-build-use-the-system-math-library-instead-of-llvm-libc.patch
Patch8: 0009-build-use-the-system-dragonbox-headers.patch
Patch9: 0010-build-include-climits-for-CHAR_BIT-in-memcopy-h.patch
Patch10: 0011-tests-use-system-fp16-headers.patch
Patch11: 0012-tests-skip-tests-that-need-llvm-libc-math-or-temporal.patch

BuildRequires: gn >= 0.2629
BuildRequires: libgmock-devel
BuildRequires: pkgconfig
BuildRequires: libicu-devel
BuildRequires: libabseil-cpp-devel
BuildRequires: highway-devel
BuildRequires: libgtest-devel
BuildRequires: zlib-devel
BuildRequires: libsimdutf-devel
BuildRequires: jsoncpp-devel
BuildRequires: libfast_float-devel
BuildRequires: FP16-devel
BuildRequires: dragonbox-devel
BuildRequires: ninja-build
BuildRequires: clang-devel
BuildRequires: llvm-devel
BuildRequires: lld-devel
BuildRequires: gcc-c++
BuildRequires: libstdc++-devel
BuildRequires: glibc-devel
BuildRequires: python3
BuildRequires: python3-module-markupsafe
BuildRequires: python3-module-jinja2
BuildRequires: binutils
BuildRequires: /proc

%description
V8 is Google's open source high-performance JavaScript and WebAssembly
engine, written in C++. It is used in Chrome and Node.js, among others.

This package contains the d8 JavaScript shell.

%package -n libv8_%{soname}
Summary: V8 JavaScript engine shared library
Group: System/Libraries

%description -n libv8_%{soname}
V8 is Google's open source high-performance JavaScript and WebAssembly
engine. This package contains the shared library.

%package devel
Summary: Development files for V8
Group: Development/Other
Requires: libabseil-cpp-devel
Requires: libv8_%{soname} = %EVR

%description devel
Development files (headers, pkg-config metadata and the shared library
link) for embedding the V8 JavaScript engine.

%prep
%setup -a1
cp -a vendor/. .
%autopatch -p1

%build
CLANG_RESOURCE_DIR=$(clang -print-resource-dir)
[ -n "$CLANG_RESOURCE_DIR" ] || {
	echo "clang -print-resource-dir failed" >&2
	exit 1
}
CLANG_VER=${CLANG_RESOURCE_DIR##*/}
CLANG_VER=${CLANG_VER%%.*}
CLANG_BASE=${CLANG_RESOURCE_DIR%/lib*/clang/*}

# GN expects clang resources under $clang_base_path/lib/clang while ALT
# installs them under lib64. Provide a compatible prefix via symlinks.
rm -rf clangbase && mkdir clangbase
ln -s "$CLANG_BASE/bin" clangbase/bin
if [ -d "$CLANG_BASE/lib64/clang" ]; then
	ln -s "$CLANG_BASE/lib64" clangbase/lib
	ln -s "$CLANG_BASE/lib64" clangbase/lib64
else
	ln -s "$CLANG_BASE/lib" clangbase/lib
	ln -s "$CLANG_BASE/lib" clangbase/lib64
fi
CLANG_BASE=$PWD/clangbase

export CC="$CLANG_BASE/bin/clang"
export CXX="$CLANG_BASE/bin/clang++"

ARGS="is_debug=false is_component_build=false symbol_level=0 v8_symbol_level=0 \
  is_clang=true clang_base_path=\"$CLANG_BASE\" clang_version=\"$CLANG_VER\" \
  clang_use_chrome_plugins=false use_lld=true \
  use_custom_libcxx=false use_custom_libcxx_for_host=false \
  use_sysroot=false use_glib=false use_gio=false \
  treat_warnings_as_errors=false \
  v8_enable_i18n_support=true v8_enable_temporal_support=false \
  v8_enable_sandbox=false v8_enable_backtrace=true \
  v8_monolithic=true v8_monolithic_for_shared_library=true \
  v8_use_external_startup_data=false v8_enable_fuzztest=false \
  v8_use_metagen_instance_types=false icu_use_data_file=false \
  v8_generate_external_defines_header=true"

gn gen out/Release --root-target=//:d8 --root-target=//:v8_monolith --args="$ARGS"

ninja -C out/Release -j$(nproc) d8 v8_monolith v8_dump_build_config \
	v8_unittests cctest

SYSLIBS=$(pkg-config --libs icu-i18n icu-uc simdutf libhwy zlib \
	absl_btree absl_flat_hash_map absl_flat_hash_set absl_function_ref \
	absl_int128 absl_node_hash_map absl_node_hash_set absl_overload \
	absl_str_format absl_synchronization absl_time)
"$CLANG_BASE/bin/clang++" -fuse-ld=lld -shared -o libv8.so.%{soname} \
	-Wl,-soname,libv8.so.%{soname} \
	-Wl,--whole-archive out/Release/obj/libv8_monolith.a -Wl,--no-whole-archive \
	-lpthread -ldl -lm -lrt -latomic $SYSLIBS

%check
python3 tools/run-tests.py --outdir=out/Release -j$(nproc) \
	mjsunit intl message webkit debugger cctest unittests

%install
install -d %buildroot%_bindir %buildroot%_libdir %buildroot%_includedir/v8 \
	%buildroot%_libdir/pkgconfig
install -m755 out/Release/d8 %buildroot%_bindir/d8
install -m755 libv8.so.%{soname} %buildroot%_libdir/
ln -s libv8.so.%{soname} %buildroot%_libdir/libv8.so
cp -a include/*.h %buildroot%_includedir/v8/
cp -a include/cppgc %buildroot%_includedir/v8/
cp -a include/libplatform %buildroot%_includedir/v8/
install -m644 out/Release/gen/include/v8-gn.h %buildroot%_includedir/v8/
rm -f %buildroot%_includedir/v8/cppgc/DEPS %buildroot%_includedir/v8/libplatform/DEPS

# V8-internal headers used by embedders of the inspector protocol API
cp -a out/Release/gen/include/inspector %buildroot%_includedir/v8
# mimic the source tree layout
ln -s . %buildroot%_includedir/v8/include
# and dependencies
cpio -pmd %buildroot%_includedir/v8 << EOF
src/base/abort-mode.h
src/base/algorithm.h
src/base/atomic-utils.h
src/base/atomicops.h
src/base/base-export.h
src/base/bit-field.h
src/base/bits.h
src/base/build_config.h
src/base/compiler-specific.h
src/base/enum-set.h
src/base/flags.h
src/base/hashing.h
src/base/immediate-crash.h
src/base/logging.h
src/base/macros.h
src/base/memcopy.h
src/base/strong-alias.h
src/base/template-utils.h
src/base/vector.h
src/base/numbers/diy-fp.h
src/base/numbers/double.h
src/common/globals.h
src/debug/debug-interface.h
src/debug/interface-types.h
src/inspector/string-16.h
src/inspector/string-util.h
src/inspector/v8-string-conversions.h
EOF

mkdir -p %buildroot%_includedir/v8/src/inspector/protocol
install -m644 out/Release/gen/src/inspector/protocol/*.h \
	%buildroot%_includedir/v8/src/inspector/protocol
mkdir -p %buildroot%_includedir/v8/third_party/inspector_protocol/crdtp
install -m644 third_party/inspector_protocol/crdtp/*.h \
	%buildroot%_includedir/v8/third_party/inspector_protocol/crdtp
mkdir -p %buildroot%_includedir/v8/third_party/rapidhash-v8
install -m644 third_party/rapidhash-v8/*.h \
	%buildroot%_includedir/v8/third_party/rapidhash-v8

cat > %buildroot%_libdir/pkgconfig/v8.pc <<EOF
prefix=%_prefix
exec_prefix=%_exec_prefix
libdir=%_libdir
includedir=%_includedir

Name: v8
Description: Google V8 JavaScript engine
Version: %version
Libs: -L\${libdir} -lv8
Libs.private: -lpthread -ldl -lm
Cflags: -I\${includedir}/v8
EOF

%files
%_bindir/d8
%doc LICENSE

%files -n libv8_%{soname}
%_libdir/libv8.so.%{soname}

%files devel
%_includedir/v8/
%_libdir/libv8.so
%_libdir/pkgconfig/v8.pc

%changelog
* Thu Dec 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 15.5.35.25-alt2
- packaged selected internal headers to v8-devel

* Mon Nov 23 2026 Ilya Muhamadeev <nicourced@altlinux.org> 15.5.35.25-alt1
- Initial build.
