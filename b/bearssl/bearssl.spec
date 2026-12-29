Name: bearssl
Version: 0.6
Release: alt1

Summary: BearSSL implementation of SSL/TLS

License: MIT
Group: System/Libraries
URL: https://www.bearssl.org/

# Source-url: https://www.bearssl.org/bearssl-0.6.tar.gz
Source: %name-%version.tar
Patch1: 966078b.patch
Patch2: 420f50c.patch
Patch3: 52a69fe.patch
Patch4: f0ddbc3.patch
Patch5: 924921d.patch
Patch6: b715b43.patch
Patch7: 252dba9.patch
Patch8: dda1f8a.patch
Patch9: b2ec203.patch
Patch10: d40d23b.patch
Patch11: 6a691e6.patch
Patch12: 46f7ddd.patch
Patch13: 3479195.patch
Patch14: 7bea48e.patch

BuildRequires: gcc
BuildRequires: make
BuildRequires: pkgconfig

%description
BearSSL is a small SSL/TLS implementation in C with cryptographic primitives,
TLS protocol support, and X.509 certificate handling.

%package -n libbearssl0
Summary: BearSSL shared library
Group: System/Libraries

%description -n libbearssl0
The BearSSL shared library for applications using the BearSSL API.

%package -n libbearssl-devel
Summary: Development files for BearSSL
Group: Development/C
Requires: libbearssl0 = %EVR

%description -n libbearssl-devel
Headers and pkg-config metadata for developing applications with BearSSL.

%package -n libbrssl-tools0
Summary: Shared support library for BearSSL tools
Group: System/Libraries
Requires: libbearssl0 = %EVR

%description -n libbrssl-tools0
Shared support routines used by BearSSL command-line tools and consumers.

%package -n libbrssl-tools-devel
Summary: Development files for BearSSL tool support
Group: Development/C
Requires: libbrssl-tools0 = %EVR
Requires: libbearssl-devel = %EVR

%description -n libbrssl-tools-devel
Linker file and headers for applications using BearSSL tool support routines.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1
rm -f T0Comp.exe

%build
mkdir -p conf
cat > conf/debian.mk <<'CONF'
# ALT Linux config based on Debian's shared-library build.
include conf/Unix.mk
BUILD=build
CC=gcc
AR=ar
LD=gcc
LDDLL=gcc
D=.so.0.6
CFLAGS+=%optflags -fPIC
LDFLAGS+=%optflags -fPIC
LDDLLFLAGS+=%optflags -fPIC -shared -Wl,-soname,libbearssl.so.0
TOOLS=no
TESTS=no
CONF
%make_build CONF=debian
ln -sf libbearssl.so.0.6 build/libbearssl.so.0
ln -sf libbearssl.so.0.6 build/libbearssl.so
gcc %optflags -Iinc -Isrc -Itools -fPIC -shared \
    -Wl,-soname,libbrssl-tools.so.0 -o build/libbrssl-tools.so.0 \
    tools/vector.c tools/xmem.c tools/names.c tools/certs.c tools/files.c \
    -Lbuild -lbearssl

%check
%make_build CONF=debian tests
LD_LIBRARY_PATH=build build/testcrypto all
LD_LIBRARY_PATH=build build/testx509

%install
install -d %buildroot%_libdir
install -pm 0755 build/libbearssl.so.0.6 %buildroot%_libdir/libbearssl.so.0.6
ln -s libbearssl.so.0.6 %buildroot%_libdir/libbearssl.so.0
ln -s libbearssl.so.0.6 %buildroot%_libdir/libbearssl.so
install -pm 0755 build/libbrssl-tools.so.0 %buildroot%_libdir/libbrssl-tools.so.0
ln -s libbrssl-tools.so.0 %buildroot%_libdir/libbrssl-tools.so

install -d %buildroot%_includedir/bearssl/private
install -pm 0644 inc/*.h %buildroot%_includedir/bearssl/
install -pm 0644 src/inner.h src/config.h %buildroot%_includedir/bearssl/private/
install -d %buildroot%_includedir/bearssl/tools
install -pm 0644 tools/brssl.h %buildroot%_includedir/bearssl/tools/
install -d %buildroot%_includedir
ln -s bearssl/bearssl.h %buildroot%_includedir/bearssl.h

install -d %buildroot%_pkgconfigdir
cat > %buildroot%_pkgconfigdir/bearssl.pc <<'PC'
prefix=%_prefix
libdir=%_libdir
includedir=%_includedir

Name: BearSSL
Description: BearSSL TLS and cryptography library
Version: %version
Libs: -L${libdir} -lbearssl
Cflags: -I${includedir}/bearssl
PC

%files
%doc README.txt LICENSE.txt

%files -n libbearssl0
%_libdir/libbearssl.so.0.6
%_libdir/libbearssl.so.0

%files -n libbearssl-devel
%_libdir/libbearssl.so
%_includedir/bearssl.h
%dir %_includedir/bearssl
%_includedir/bearssl/*.h
%_includedir/bearssl/private/
%_pkgconfigdir/bearssl.pc

%files -n libbrssl-tools0
%_libdir/libbrssl-tools.so.0

%files -n libbrssl-tools-devel
%_libdir/libbrssl-tools.so
%dir %_includedir/bearssl/tools
%_includedir/bearssl/tools/brssl.h

%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.6-alt1
- initial build for ALT Sisyphus.

