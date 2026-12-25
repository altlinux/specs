%define abiversion 7.10

Name: libpqxx%abiversion
Summary: Legacy C++ client library for PostgreSQL
License: BSD-3-Clause
Epoch: 1
Version: 7.10.5
Release: alt2
Group: System/Legacy libraries
Url: https://pqxx.org
VCS: https://github.com/jtv/libpqxx/
Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: gcc-c++ cmake ninja-build postgresql-devel

%description
This package provides the legacy %abiversion ABI of libpqxx, the C++
client library for PostgreSQL.

%package -n libpqxx
Summary: Legacy C++ client library for PostgreSQL
Group: System/Legacy libraries

%description -n libpqxx
This shared library is required by applications built against libpqxx
%abiversion. For new development, use libpqxx-devel.

%prep
%setup
%ifarch %e2k
sed -i '/Args, Args/{N;s/\.\.\./ /g}' include/pqxx/internal/conversions.hxx
%endif

%build
%cmake -G Ninja \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_TEST=OFF
%cmake_build

%install
install -Dpm755 -t %buildroot%_libdir %_cmake__builddir/src/libpqxx-%abiversion.so

%files -n libpqxx
%doc --no-dereference COPYING
%_libdir/libpqxx-%abiversion.so

%changelog
* Fri Dec 25 2026 Anton Farygin <rider@altlinux.org> 1:7.10.5-alt2
- Renamed the source package to libpqxx7.10 and kept the libpqxx binary package.

* Sat Jan 10 2026 Anton Farygin <rider@altlinux.org> 1:7.10.5-alt1
- 7.10.3 -> 7.10.5

* Fri Oct 31 2025 Anton Farygin <rider@altlinux.com> 1:7.10.3-alt1
- 7.10.1 -> 7.10.3

* Mon Apr 07 2025 Anton Farygin <rider@altlinux.com> 1:7.10.1-alt1
- 7.10.0 -> 7.10.1

* Mon Dec 23 2024 Anton Farygin <rider@altlinux.ru> 1:7.10.0-alt1
- 7.7.5 -> 7.10.0
- disabled documentation build

* Fri Oct 13 2023 Igor Vlasenko <viy@altlinux.org> 1:7.7.5-alt2_2
- e2k support

* Tue Oct 10 2023 Igor Vlasenko <viy@altlinux.org> 1:7.7.5-alt1_2
- update to new release by fcimport

* Mon Oct 25 2021 Igor Vlasenko <viy@altlinux.org> 1:7.6.0-alt1_1
- update to new release by fcimport

* Sun Jan 12 2020 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt2_17
- fixed build

* Mon May 07 2018 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt2_13
- update to new release by fcimport

* Wed Jan 17 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 1:4.0.1-alt2_10
- Updated build dependencies.

* Wed Sep 27 2017 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt1_10
- update to new release by fcimport

* Thu Aug 03 2017 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt1_8
- update to new release by fcimport

* Mon Feb 15 2016 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt1_6
- update to new release by fcimport

* Sun Dec 27 2015 Igor Vlasenko <viy@altlinux.ru> 1:4.0.1-alt1_5
- update to new release by fcimport

* Sat Jul 11 2015 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.2-alt2_0.6.1
- Rebuilt for gcc5 C++11 ABI (ALT#31135).

* Tue Jun 03 2014 Igor Vlasenko <viy@altlinux.ru> 1:3.2-alt2_0.6
- fixed build

* Tue Sep 24 2013 Igor Vlasenko <viy@altlinux.ru> 1:3.2-alt1_0.6
- update to new release by fcimport

* Mon Aug 12 2013 Igor Vlasenko <viy@altlinux.ru> 1:3.2-alt1_0.5
- update to new release by fcimport

* Fri Apr 26 2013 Igor Vlasenko <viy@altlinux.ru> 1:3.2-alt1_0.4
- initial fc import

