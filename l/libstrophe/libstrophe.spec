Name: libstrophe
Version: 0.14.0
Release: alt1

Summary: A lightweight XMPP client library written in C
Group: System/Libraries
License: GPL-3.0-or-later
URL: https://strophe.im/libstrophe
VCS: https://github.com/strophe/libstrophe

Source: %name-%version.tar
Patch0: 0001-Use-void-to-store-function-pointer-when-compiled-as-.patch

BuildRequires: doxygen
BuildRequires: libexpat-devel
BuildRequires: libssl-devel
BuildRequires: zlib-devel

%description
libstrophe is a lightweight XMPP client library written in C. It has
minimal dependencies and is configurable for various environments. It
runs well on both Linux, Unix, and Windows based platforms.

Its goals are:

- usable quickly
- well documented
- reliable

%package devel
Group: Development/C
Summary: Development environment for %name
Requires: %name

%description devel
Development environment for %name

%prep
%setup
%autopatch -p1

%build
%autoreconf
%configure
%make_build
doxygen

%install
%makeinstall

rm -fv %buildroot%_libdir/*.a

%check
%make check

%files
%_libdir/*.so.*

%files devel
%doc README.markdown docs
%_includedir/*
%_libdir/*.so
%_pkgconfigdir/*

%changelog
* Tue Dec 01 2026 Ulysses Apokin <ulysses@altlinux.org> 0.14.0-alt1
- New version.
- Fix FTBFS.

* Sat Apr 06 2024 Daniel Zagaynov <kotopesutility@altlinux.org> 0.13.1-alt1
- Update to upstream 0.13.1

* Wed Oct 20 2021 Grigory Ustinov <grenka@altlinux.org> 0.10.1-alt1
- Automatically updated to 0.10.1.

* Tue Dec 17 2019 Grigory Ustinov <grenka@altlinux.org> 0.9.3-alt1
- Build new version.
- Build from git.

* Wed Aug 29 2018 Grigory Ustinov <grenka@altlinux.org> 0.9.2-alt1.1
- NMU: Rebuild with new openssl 1.1.0.

* Sun Jul 22 2018 Fr. Br. George <george@altlinux.ru> 0.9.2-alt1
- Autobuild version bump to 0.9.2
- Introduce .so

* Thu Dec 13 2012 Fr. Br. George <george@altlinux.ru> 0.8-alt1
- Initial build
