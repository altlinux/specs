Name: nim-sds
Version: 0.4.0
Release: alt2

Summary: Nim implementation of the SDS reliability protocol

License: MIT AND Apache-2.0
Group: System/Libraries
URL: https://github.com/logos-messaging/nim-sds

# Source-url: https://github.com/logos-messaging/nim-sds.git
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: nim
BuildRequires: gcc
BuildRequires: binutils
BuildRequires: pkgconfig(tinycbor)
BuildRequires: pkgconfig(bearssl)
BuildRequires: nim-unittest2
BuildRequires: nim-bearssl
BuildRequires: nim-intops
BuildRequires: nim-npeg
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-testutils
BuildRequires: nim-httputils
BuildRequires: nim-chronos
BuildRequires: nim-metrics
BuildRequires: nim-faststreams
BuildRequires: nim-serialization
BuildRequires: nim-protobuf-serialization
BuildRequires: nim-cbor-serialization
BuildRequires: nim-json-serialization
BuildRequires: nim-chronicles
BuildRequires: nim-ffi
BuildRequires: nim-stint

%description
Nim implementation of the end-to-end reliability protocol, providing a
shared library and a C interface for native clients.

%define soname 1

%package -n libsds%{soname}
Summary: Shared library for nim-sds
Group: System/Libraries
Obsoletes: libsds0 < %EVR

%description -n libsds%{soname}
The runtime shared library for the nim-sds reliability protocol.

%package -n libsds-devel
Summary: Development files for nim-sds
Group: Development/C
Requires: libsds%{soname} = %EVR

%description -n libsds-devel
Header and linker files for developing programs using nim-sds.

%prep
%setup

%build
nim c --noNimblePath --path:%_datadir/nimble -d:release -d:disableMarchNative \
    --passC:"%optflags" --passL:-Wl,-soname,libsds.so.%{soname} \
    library/libsds.nim

%check
readelf -d build/libsds.so | grep '(SONAME).*\[libsds.so.%{soname}\]'
test -s build/generated/sds.h
test -s build/generated/nim_ffi_prelude.h
test -s build/generated/nim_ffi_cbor.h

%install
install -Dpm 0755 build/libsds.so %buildroot%_libdir/libsds.so.%{soname}
ln -s libsds.so.%{soname} %buildroot%_libdir/libsds.so
install -Dpm 0644 library/libsds.h %buildroot%_includedir/libsds/libsds.h
install -d %buildroot%_includedir/libsds/generated
install -pm 0644 build/generated/*.h %buildroot%_includedir/libsds/generated/
cat > %buildroot%_includedir/libsds.h <<'HEADER'
#include <libsds/libsds.h>
HEADER
install -d %buildroot%_pkgconfigdir
cat > %buildroot%_pkgconfigdir/libsds.pc <<'PC'
prefix=%_prefix
libdir=%_libdir
includedir=%_includedir

Name: libsds
Description: SDS reliability protocol C interface
Version: %version
Requires: tinycbor
Libs: -L${libdir} -lsds
Cflags: -I${includedir}/libsds
PC
# Install runtime docs explicitly: a relative %doc would clear this directory.
install -d %buildroot%_docdir/libsds%{soname}-%version
install -pm 0644 LICENSE-MIT LICENSE-APACHE %buildroot%_docdir/libsds%{soname}-%version/
# Nim compiles imported modules into the shared library; retain their licenses.
for pkg in nim-unittest2 nim-bearssl nim-intops nim-npeg nim-results nim-stew nim-testutils nim-httputils nim-chronos nim-metrics nim-faststreams nim-serialization nim-protobuf-serialization nim-cbor-serialization nim-json-serialization nim-chronicles nim-ffi nim-stint; do
    for docdir in %_docdir/"$pkg"-*; do
        test -d "$docdir" || continue
        target=%buildroot%_docdir/libsds%{soname}-%version/licenses/"${docdir##*/}"
        install -d "$target"
        cp -aL "$docdir"/LICENSE* "$target/"
    done
done

%files
%doc README.md

%files -n libsds%{soname}
%doc %_docdir/libsds%{soname}-%version/
%_libdir/libsds.so.%{soname}

%files -n libsds-devel
%_includedir/libsds.h
%_includedir/libsds/
%_libdir/libsds.so
%_pkgconfigdir/libsds.pc


%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.0-alt2
- new version 0.4.0
- use system BearSSL; drop BuildRequires: bearssl-source.
- add BuildRequires: pkgconfig(bearssl).

* Mon Dec 07 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.0-alt1
- new version 0.4.0
- build with system Nim modules without network access.
- bump the shared library ABI to 1 for the new C interface.
- install generated headers and pkg-config metadata.
- add BuildRequires: bearssl-source, binutils, nim-bearssl,
  nim-cbor-serialization, nim-chronicles, nim-chronos, nim-faststreams,
  nim-ffi, nim-httputils, nim-intops, nim-json-serialization, nim-metrics,
  nim-npeg, nim-protobuf-serialization, nim-results, nim-serialization,
  nim-stew, nim-stint, nim-testutils, nim-unittest2, pkgconfig(tinycbor).
- drop BuildRequires: libgmp-devel, lsb-release, openssl-devel,
  rpm-build-cmake, which, zip.

* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.4-alt1
- initial build for ALT Sisyphus.
