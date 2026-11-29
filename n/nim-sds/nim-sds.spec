Name: nim-sds
Version: 0.3.4
Release: alt1

Summary: Nim implementation of the SDS reliability protocol

License: MIT AND Apache-2.0
Group: System/Libraries
URL: https://github.com/logos-messaging/nim-sds

# Source-url: https://github.com/logos-messaging/nim-sds.git
Source: %name-%version.tar

BuildRequires: nim
BuildRequires: gcc
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: which
BuildRequires: zip
BuildRequires: lsb-release
BuildRequires: openssl-devel
BuildRequires: libgmp-devel

%description
Nim implementation of the end-to-end reliability protocol, providing a
shared library and a C interface for native clients.

%define soname 0

%package -n libsds%{soname}
Summary: Shared library for nim-sds
Group: System/Libraries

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
mkdir -p .build-tools
printf '#!/bin/sh\necho %{version}\n' > .build-tools/git
chmod 0755 .build-tools/git
export PATH="$PWD/.build-tools:$PATH"
make nimbus-build-system-paths
make nimbus-build-system-nimble-dir
NIMFLAGS="-d:disableMarchNative -d:git_revision_override=%{version}" \
%make_build libsds USE_SYSTEM_NIM=1 NIM_PARAMS="--passL:-Wl,-soname,libsds.so.%{soname}"

%install
install -Dpm 0755 build/libsds.so %buildroot%_libdir/libsds.so.%{soname}
ln -s libsds.so.%{soname} %buildroot%_libdir/libsds.so
install -Dpm 0644 library/libsds.h %buildroot%_includedir/libsds.h
install -Dpm 0644 vendor/nim-stew/LICENSE-MIT %buildroot%_docdir/libsds0-%version/license/LICENSE-nim-stew-MIT
install -Dpm 0644 vendor/nim-stew/LICENSE-APACHEv2 %buildroot%_docdir/libsds0-%version/license/LICENSE-nim-stew-APACHEv2
install -Dpm 0644 vendor/nim-serialization/LICENSE-MIT %buildroot%_docdir/libsds0-%version/license/LICENSE-nim-serialization-MIT
install -Dpm 0644 vendor/nim-serialization/LICENSE-APACHEv2 %buildroot%_docdir/libsds0-%version/license/LICENSE-nim-serialization-APACHEv2

%files
%doc README.md

%files -n libsds%{soname}
%_libdir/libsds.so.%{soname}
%_docdir/libsds0-%version/license/LICENSE-nim-stew-MIT
%_docdir/libsds0-%version/license/LICENSE-nim-stew-APACHEv2
%_docdir/libsds0-%version/license/LICENSE-nim-serialization-MIT
%_docdir/libsds0-%version/license/LICENSE-nim-serialization-APACHEv2

%files -n libsds-devel
%_includedir/libsds.h
%_libdir/libsds.so

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.4-alt1
- initial build for ALT Sisyphus.

