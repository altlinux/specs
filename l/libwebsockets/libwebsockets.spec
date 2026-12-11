%define _unpackaged_files_terminate_build 1
%define abiversion 23

%def_with evlib_plugins
%if_with evlib_plugins
%define _evlib_plugins ON
%else
%define _evlib_plugins OFF
%endif

Name: libwebsockets
Version: 5.1.0
Release: alt1

Summary: A lightweight C library for Websockets

License: MIT and Apache-2.0 and BSD-3-Clause and Zlib and CC0
Group: Development/C
Url: http://libwebsockets.org

# Source-url: https://github.com/warmcat/libwebsockets/archive/v%version.tar.gz#/%name-%version.tar.gz
Source: %name-%version.tar

BuildRequires: rpm-build-cmake
BuildRequires: gcc-c++
BuildRequires: libssl-devel
BuildRequires: zlib-devel
%if_with evlib_plugins
BuildRequires: libev-devel
BuildRequires: libuv-devel
BuildRequires: glib2-devel
%endif
BuildRequires: libcap-devel

%description
This is the libwebsockets C library for lightweight websocket clients and
servers.

%package -n %name%abiversion
Summary: Shared libraries of %name
Group: System/Libraries
# https://fedoraproject.org/wiki/Bundled_Libraries
Provides: bundled(sha1-hollerbach)
Provides: bundled(base64-decode)
Provides: bundled(ssl-http2)
%if_with evlib_plugins
# the event loop plugins are loaded with dlopen, not found by autodeps
Requires: %name-evlib = %EVR
%endif

%description -n %name%abiversion
This package contains the shared libraries of libwebsockets,
a lightweight websocket library for C clients and servers.

%if_with evlib_plugins
%package evlib
Summary: Event loop plugins for %name
Group: System/Libraries
# 5.0.0-alt2 shipped these plugins in libwebsockets22; the legacy
# libwebsockets22 release does not, so it must be updated together
Conflicts: libwebsockets22 < 5.0.0-alt3

%description evlib
This package contains the libuv, libev and GLib event loop plugins
loaded at runtime by %name.
%endif

%package devel
Group: Development/C
Summary: Headers for developing programs that will use %name
Requires: %name%abiversion = %EVR
%if_with evlib_plugins
# LibwebsocketsTargets.cmake imports the evlib plugins: CMake fails when they are missing (mosquitto)
Requires: %name-evlib = %EVR
%endif

%description devel
This package contains the header files needed for developing
%name applications.

%package tests
Group: Development/C
Summary: Tests to use with %name
Requires: %name%abiversion = %EVR

%description tests
This package contains the tests for %name applications.

%prep
%setup
#patch -p1

%build
%cmake \
    -DLWS_LINK_TESTAPPS_DYNAMIC=ON \
    -DLWS_IPV6=ON \
    -DLWS_WITH_HTTP3=OFF \
    -DLWS_WITH_SOCKS5=ON \
    -DLWS_WITH_EVLIB_PLUGINS=%_evlib_plugins \
    -DLWS_WITH_LIBUV=%_evlib_plugins \
    -DLWS_WITH_LIBEV=%_evlib_plugins \
    -DLWS_WITH_GLIB=%_evlib_plugins \
    -DLWS_WITHOUT_BUILTIN_GETIFADDRS=ON \
    -DLWS_USE_BUNDLED_ZLIB=OFF \
    -DLWS_WITHOUT_BUILTIN_SHA1=ON \
    -DLWS_WITH_EXTERNAL_POLL=ON \
    -DDISABLE_WERROR=ON \
    -DLWS_WITH_STATIC=OFF \
    -DLWS_WITH_MINIMAL_EXAMPLES=OFF
%cmake_build

%install
%cmakeinstall_std
find %buildroot -name '*.la' -exec rm -f {} ';'
find %buildroot -name '*.a' -exec rm -f {} ';'
find %buildroot -name '*_static.pc' -exec rm -f {} ';'

%files -n %name%abiversion
%doc README.md changelog
%doc LICENSE
%_libdir/%name.so.%abiversion

%if_with evlib_plugins
%files evlib
%_libdir/%name-evlib_ev.so
%_libdir/%name-evlib_glib.so
%_libdir/%name-evlib_uv.so
%endif

%files devel
%doc READMEs/README.coding.md READMEs/ changelog
%doc LICENSE
%_includedir/%name.h
%_includedir/lws_config.h
%_includedir/%name
%_libdir/%name.so
%_pkgconfigdir/%name.pc
%_libdir/cmake/%name/

%files tests
%doc READMEs/README.coding.md READMEs/README.test-apps.md
%doc LICENSE
%_bindir/%name-test-*
%_datadir/%name-test-server/
%_datadir/%name/fonts/

%changelog
* Thu Nov 05 2026 Vitaly Lipatov <lav@altlinux.ru> 5.1.0-alt1
- new version 5.1.0
- build according to Shared Libs Policy: rename binary subpackage to
  libwebsockets23 (soname libwebsockets.so.23)
- move the event loop plugins to the libwebsockets-evlib subpackage
- require libwebsockets-evlib from -devel (imported by the CMake targets)
- pack the upstream MCUFont fonts in -tests

* Mon Nov 02 2026 Vitaly Lipatov <lav@altlinux.ru> 5.0.0-alt2
- pack CMake config files in -devel and expose cmake(libwebsockets).
- added BuildRequires: rpm-build-cmake, replacing cmake and rpm-macros-cmake.
- enable external poll support.

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 5.0.0-alt1
- new version 5.0.0 (soname libwebsockets.so.22, binary subpackage libwebsockets22)
- build with IPv6 support (closes: #60770)
- build with SOCKS5 proxy support (LWS_WITH_SOCKS5) for client connections
- build with event loop plugins again (closes: #60751)
- build without HTTP/3 (it requires GnuTLS instead of OpenSSL)

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 4.5.8-alt1
- new version 4.5.8

* Sun Jun 28 2026 Vitaly Lipatov <lav@altlinux.ru> 4.5.2-alt2
- fixed FTBFS with gcc 15: disable -Werror on all arches (DISABLE_WERROR)

* Wed May 06 2026 Vitaly Lipatov <lav@altlinux.ru> 4.5.2-alt1
- new version 4.5.2
- disable minimal examples build (link error)
- build according to Shared Libs Policy: rename binary subpackage to libwebsockets21
- disable evlib_plugins build by default (unversioned plugin .so conflicts
  between ABI versions); enable with --with evlib_plugins

* Sun May 25 2025 Vitaly Lipatov <lav@altlinux.ru> 4.3.5-alt1
- new version 4.3.5 (with rpmrb script)

* Mon Dec 25 2023 Vitaly Lipatov <lav@altlinux.ru> 4.3.3-alt1
- new version 4.3.3 (with rpmrb script)

* Fri Jul 14 2023 Gleb F-Malinovskiy <glebfm@altlinux.org> 4.3.2-alt2
- NMU: backported upstream commit to fix FTBFS with gcc13 (thx Andy Green).
- Fixed License: tag.

* Mon Jun 27 2022 Dmitry Lyalyaev <fruktime@altlinux.org> 4.3.2-alt1
- new version 4.3.2

* Sun Sep 12 2021 Vitaly Lipatov <lav@altlinux.ru> 4.2.2-alt1
- new version 4.2.2 (with rpmrb script)

* Wed Aug 25 2021 Vitaly Lipatov <lav@altlinux.ru> 4.2.0-alt3
- drop BR thrown in 4.2.0-alt1

* Wed Jul 07 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 4.2.0-alt2
- Disabled -Werror for Elbrus

* Tue Jun 29 2021 Nikolay A. Fetisov <naf@altlinux.org> 4.2.0-alt1
- New version

* Thu Oct 11 2018 Vitaly Lipatov <lav@altlinux.ru> 2.4.2-alt1
- initial build for ALT Sisyphus

* Thu Mar 15 2018 Fabian Affolter <mail@fabian-affolter.ch> - 2.4.2-1
- Update to latest upstream release 2.4.2 (rhbz#1504377)

* Fri Feb 16 2018 Fabian Affolter <mail@fabian-affolter.ch> - 2.4.1-1
- Update to latest upstream release 2.4.1 (rhbz#1504377)

* Wed Feb 07 2018 Fedora Release Engineering <releng@fedoraproject.org> - 2.4.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Fri Oct 20 2017 Fabian Affolter <mail@fabian-affolter.ch> - 2.4.0-1
- Update to latest upstream release 2.4.0 (rhbz#1504377)

* Thu Aug 03 2017 Fedora Release Engineering <releng@fedoraproject.org> - 2.3.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Binutils_Mass_Rebuild

* Sat Jul 29 2017 Fabian Affolter <mail@fabian-affolter.ch> - 2.3.0-1
- Update to latest upstream release 2.3.0 (rhbz#1472509)

* Wed Jul 26 2017 Fedora Release Engineering <releng@fedoraproject.org> - 2.2.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Thu May 11 2017 Fabian Affolter <mail@fabian-affolter.ch> - 2.2.0-1
- Update to latest upstream release 2.2.1 (rhbz#1437272)

* Sat Mar 25 2017 Fabian Affolter <mail@fabian-affolter.ch> - 2.2.0-1
- Update to latest upstream release 2.2.0 (rhbz#1422477)

* Tue Mar 14 2017 Fabian Affolter <mail@fabian-affolter.ch> - 2.1.1-1
- Update to latest upstream release 2.1.1 (rhbz#1422477)

* Fri Feb 10 2017 Fedora Release Engineering <releng@fedoraproject.org> - 2.1.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Thu Nov 17 2016 Fabian Affolter <mail@fabian-affolter.ch> - 2.1.0-2
- Move tests (rhbz#1390538)

* Thu Nov 17 2016 Fabian Affolter <mail@fabian-affolter.ch> - 2.1.0-1
- Update to latest upstream release 2.1.0 (rhbz#1376257)

* Mon Oct 31 2016 Fabian Affolter <mail@fabian-affolter.ch> - 2.0.3-1
- Update to latest upstream release 2.0.3

* Wed Aug 03 2016 Fabian Affolter <mail@fabian-affolter.ch> - 2.0.2-1
- Update to latest upstream release 2.0.2 (rhbz#1358988)

* Sat Apr 16 2016 Fabian Affolter <mail@fabian-affolter.ch> - 1.7.5-1
- Update licenses
- Update to latest upstream release 1.7.5

* Tue Mar 22 2016 Fabian Affolter <mail@fabian-affolter.ch> - 1.7.4-1
- Update licenses
- Update to latest upstream release 1.7.4

* Sun Jan 24 2016 Fabian Affolter <mail@fabian-affolter.ch> - 1.6.1-2
- Update to latest upstream release 1.6.1

* Fri Jan 22 2016 Fabian Affolter <mail@fabian-affolter.ch> - 1.5.1-2
- Update spec file
- Update to latest upstream release 1.5.1

* Wed Mar 04 2015 Fabian Affolter <mail@fabian-affolter.ch> - 1.3-2
- Introduce license tag
- Including .cmake files in dev package
- Switch to github source

* Wed Mar 04 2015 Fabian Affolter <mail@fabian-affolter.ch> - 1.3-1
- Initial package for Fedora
