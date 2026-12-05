%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%define soname 14
%set_verify_elf_method strict

%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: libnghttp2
Version: 1.71.0
Release: alt1

Summary: HTTP/2.0 C Library
Group: System/Libraries
License: MIT

Url: https://github.com/nghttp2/nghttp2
Source: %name-%version.tar

Source100: %name-%version-tests-munit.tar
Source101: %name-%version-third-party-mruby.tar
Source102: %name-%version-third-party-neverbleed.tar
Source103: %name-%version-third-party-urlparse.tar
Source104: %name-%version-third-party-urlparse-http-parser.tar
Source105: %name-%version-third-party-urlparse-munit.tar

BuildRequires: zlib-devel libev-devel libevent-devel libxml2-devel libjansson-devel libssl-devel gcc-c++ CUnit-devel libjemalloc-devel libcares-devel
BuildRequires: libsystemd-devel libicu-devel

%description
%summary

%package devel
Group: Development/C
Summary: HTTP/2.0 C Library headers
Requires: %name = %EVR
%description devel
%summary

%package tools
Group: Networking/WWW
Summary: HTTP/2.0 client, server and proxy
Requires: %name = %EVR
%description tools
%summary

%prep
%setup -a100 -a101 -a102 -a103 -a104 -a105

%build
%autoreconf
%configure
%make_build

%install
%makeinstall_std

%check
%make_build check

%files tools
%_bindir/nghttp
%_bindir/nghttpd
%_bindir/nghttpx
%_bindir/h2load
%_bindir/deflatehd
%_bindir/inflatehd
%_man1dir/nghttp.1*
%_man1dir/nghttpd.1*
%_man1dir/nghttpx.1*
%_man1dir/h2load.1*

%files devel
%_includedir/nghttp2/nghttp2.h
%_includedir/nghttp2/nghttp2ver.h
%_libdir/libnghttp2.so
%_libdir/pkgconfig/libnghttp2.pc
%doc README.rst AUTHORS COPYING ChangeLog

%files
%_libdir/libnghttp2.so.%soname
%_libdir/libnghttp2.so.%soname.*
%exclude %_libdir/libnghttp2.a
%exclude %_datadir/doc/nghttp2/README.rst

%changelog
* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 1.71.0-alt1
- 1.70.0 -> 1.71.0

* Thu Aug 06 2026 Anton Farygin <rider@altlinux.org> 1.70.0-alt1
- 1.69.0 -> 1.70.0

* Mon Apr 20 2026 Anton Farygin <rider@altlinux.org> 1.69.0-alt1
- 1.68.1 -> 1.69.0

* Tue Apr 07 2026 Anton Farygin <rider@altlinux.org> 1.68.1-alt1
- 1.68.0 -> 1.68.1

* Sat Dec 20 2025 Anton Farygin <rider@altlinux.org> 1.68.0-alt1
- 1.66.0 -> 1.68.0

* Thu Jun 19 2025 Anton Farygin <rider@altlinux.com> 1.66.0-alt1
- 1.65.0 -> 1.66.0

* Thu Mar 06 2025 Anton Farygin <rider@altlinux.ru> 1.65.0-alt1
- 1.64.0 -> 1.65.0

* Sun Dec 01 2024 Anton Farygin <rider@altlinux.ru> 1.64.0-alt1
- 1.63.0 -> 1.64.0

* Fri Aug 30 2024 Anton Farygin <rider@altlinux.ru> 1.63.0-alt1
- 1.62.1 -> 1.63.0

* Sun May 19 2024 Anton Farygin <rider@altlinux.ru> 1.62.1-alt1
- 1.61.0 -> 1.62.1

* Fri Apr 05 2024 Anton Farygin <rider@altlinux.ru> 1.61.0-alt1
- 1.60.0 -> 1.61.0 (Fixes: CVE-2024-28182)

* Thu Mar 28 2024 Anton Farygin <rider@altlinux.ru> 1.60.0-alt1
- 1.59.0 -> 1.60.0

* Sat Jan 27 2024 Anton Farygin <rider@altlinux.ru> 1.59.0-alt1
- 1.59.0

* Wed Oct 11 2023 Anton Farygin <rider@altlinux.ru> 1.57.0-alt1
- 1.54.0 -> 1.57.0 (Fixes: CVE-2023-44487)

* Sun Jun 25 2023 Anton Farygin <rider@altlinux.ru> 1.54.0-alt1
- 1.53.0 -> 1.54.0

* Fri May 12 2023 Anton Farygin <rider@altlinux.ru> 1.53.0-alt1
- 1.52.0 -> 1.53.0

* Wed Feb 15 2023 Anton Farygin <rider@altlinux.ru> 1.52.0-alt1
- 1.51.0 -> 1.52.0

* Thu Nov 24 2022 Anton Farygin <rider@altlinux.ru> 1.51.0-alt1
- 1.50.0 -> 1.51.0

* Mon Oct 03 2022 Anton Farygin <rider@altlinux.ru> 1.50.0-alt1
- 1.48.0 -> 1.50.0

* Sat Jun 25 2022 Anton Farygin <rider@altlinux.ru> 1.48.0-alt1
- 1.47.0 -> 1.48.0

* Sun Mar 27 2022 Anton Farygin <rider@altlinux.ru> 1.47.0-alt1
- 1.46.0 -> 1.47.0

* Tue Dec 28 2021 Anton Farygin <rider@altlinux.ru> 1.46.0-alt1
- 1.46.0

* Mon Oct 11 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 1.41.0-alt2
- Fixed build.

* Sat Jun 20 2020 Vladimir Lettiev <crux@altlinux.org> 1.41.0-alt1
- 1.40.1 (Closes: #38626)
- Security fix: CVE-2020-11080

* Fri Jan 17 2020 Vladimir Lettiev <crux@altlinux.org> 1.40.0-alt1
- 1.40.0 (Closes: #37840)

* Sun Sep 01 2019 Vladimir Lettiev <crux@altlinux.org> 1.39.2-alt1
- 1.39.2 (Closes: #37170)
- Security fixes: CVE-2019-9511, CVE-2019-9513

* Thu Oct 11 2018 Anton Farygin <rider@altlinux.ru> 1.34.0-alt1
- 1.34.0

* Wed Aug 29 2018 Grigory Ustinov <grenka@altlinux.org> 1.26.0-alt1.1
- NMU: Rebuild with new openssl 1.1.0.

* Tue Oct 10 2017 Anton Farygin <rider@altlinux.ru> 1.26.0-alt1
- 1.26.0

* Tue Jul 11 2017 Anton Farygin <rider@altlinux.ru> 1.24.0-alt1
- 1.24.0

* Tue Sep 27 2016 Vladimir Lettiev <crux@altlinux.ru> 1.15.0-alt1
- 1.15.0

* Mon Sep 12 2016 Vladimir Lettiev <crux@altlinux.ru> 1.14.1-alt1
- 1.14.1

* Tue Mar 01 2016 Vladimir Lettiev <crux@altlinux.ru> 1.8.0-alt1
- 1.8.0

* Wed Dec 23 2015 Vladimir Lettiev <crux@altlinux.ru> 1.6.0-alt1
- 1.6.0

* Tue Dec 08 2015 Vladimir Lettiev <crux@altlinux.ru> 1.5.0-alt1
- 1.5.0

* Sun Oct 25 2015 Vladimir Lettiev <crux@altlinux.ru> 1.4.0-alt1
- 1.4.0
- enabled tests

* Fri May 16 2014 Vladimir Lettiev <crux@altlinux.ru> 0.4.0-alt3
- 0.4.0

* Thu May 01 2014 Vladimir Lettiev <crux@altlinux.ru> 0.4.0-alt2.9ca63de9
- http2 draft-12 (commit 9ca63de9)

* Fri Apr 11 2014 Vladimir Lettiev <crux@altlinux.ru> 0.4.0-alt1.27a91fc3
- http2 draft-11 (commit 27a91fc3)

* Thu Feb 27 2014 Vladimir Lettiev <crux@altlinux.ru> 0.4.0-alt0.ddf61625
- experimental release (commit ddf61625)

