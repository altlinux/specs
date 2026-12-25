%define _unpackaged_files_terminate_build 1
%define abiversion 63

Name: libfilezilla
Version: 0.60.1
Release: alt1
Summary: Small and modern C++ library
License: GPL-2.0-or-later
Group: System/Libraries
Url: https://lib.filezilla-project.org/

Source: %name-%version.tar
Source999: watch

BuildRequires: cppunit-devel doxygen gcc-c++ graphviz libnettle-devel
BuildRequires: libgnutls-devel
BuildRequires: libgmp-devel

Conflicts: libfilezilla0 < %EVR
Obsoletes: libfilezilla0 < %EVR
Provides:  libfilezilla0 = %EVR

%description
libfilezilla is a free, open source C++ library, offering some basic
functionality to build high-performing, platform-independent programs.
Some of the highlights include:

* A typesafe, multi-threaded event system that's very simple to use yet
  extremely efficient.
* Timers for periodic events.
* A datetime class that not only tracks timestamp but also their
  accuracy, which simplifies dealing with timestamps originating from
  different sources.
* Simple process handling for spawning child processes with redirected
  I/O.

%package -n libfilezilla%abiversion
Summary: Small and modern C++ library
Group: System/Libraries
Requires: libfilezilla-common
%description -n libfilezilla%abiversion
libfilezilla is a free, open source C++ library, offering some basic
functionality to build high-performing, platform-independent programs.
Some of the highlights include:

* A typesafe, multi-threaded event system that's very simple to use yet
  extremely efficient.
* Timers for periodic events.
* A datetime class that not only tracks timestamp but also their
  accuracy, which simplifies dealing with timestamps originating from
  different sources.
* Simple process handling for spawning child processes with redirected
  I/O.

%package -n libfilezilla-common
Summary: Common files for libfilezilla
Group: System/Libraries
Conflicts: libfilezilla < 0.54.1
Conflicts: libfilezilla53 < 0.54.1-alt2

%description common
Common files for libfilezilla

%description -n libfilezilla%abiversion
libfilezilla is a free, open source C++ library, offering some basic
functionality to build high-performing, platform-independent programs.
Some of the highlights include:

* A typesafe, multi-threaded event system that's very simple to use yet
  extremely efficient.
* Timers for periodic events.
* A datetime class that not only tracks timestamp but also their
  accuracy, which simplifies dealing with timestamps originating from
  different sources.
* Simple process handling for spawning child processes with redirected
  I/O.

%package devel
Summary: Development package for %name
Group: Development/C++
Requires: libfilezilla%abiversion = %EVR

%description devel
Header files for development with %name.

%prep
%setup

%build
%ifarch mipsel
export LIBS=-latomic
%endif

%configure \
	--disable-static \
	%nil

%make_build

pushd doc
make html
popd

%install
%makeinstall_std

find %buildroot -name '*.la' -delete

%find_lang %name

%check
LC_ALL=en_US.UTF-8 make check

%files -f %name.lang -n libfilezilla-common
%doc COPYING
%doc AUTHORS ChangeLog NEWS README

%files -n libfilezilla%abiversion
%_libdir/%name.so.%abiversion
%_libdir/%name.so.%abiversion.*

%files devel
%doc doc/doxygen-doc/*
%_includedir/%name/
%_libdir/%name.so
%_pkgconfigdir/%name.pc

%changelog
* Thu Dec 24 2026 Anton Farygin <rider@altlinux.org> 0.60.1-alt1
- 0.60.0 -> 0.60.1

* Mon Dec 07 2026 Anton Farygin <rider@altlinux.org> 0.60.0-alt1
- 0.59.0 -> 0.60.0

* Tue Nov 17 2026 Anton Farygin <rider@altlinux.org> 0.59.0-alt1
- 0.57.0 -> 0.59.0

* Sun Aug 23 2026 Anton Farygin <rider@altlinux.org> 0.57.0-alt1
- 0.56.1 -> 0.57.0

* Fri Jun 05 2026 Anton Farygin <rider@altlinux.org> 0.56.1-alt1
- 0.55.4 -> 0.56.1

* Thu Apr 23 2026 Anton Farygin <rider@altlinux.org> 0.55.4-alt1
- 0.55.3 -> 0.55.4

* Thu Apr 16 2026 Anton Farygin <rider@altlinux.org> 0.55.3-alt1
- 0.54.1 -> 0.55.3

* Tue Mar 03 2026 Anton Farygin <rider@altlinux.org> 0.54.1-alt2
- added common subpackage with translations to avoid conflicts during upgrade

* Tue Feb 24 2026 Anton Farygin <rider@altlinux.org> 0.54.1-alt1
- 0.54.0 -> 0.54.1

* Wed Feb 04 2026 Anton Farygin <rider@altlinux.org> 0.54.0-alt1
- 0.51.1 -> 0.54.0

* Wed Aug 13 2025 Anton Midyukov <antohami@altlinux.org> 0.51.1-alt1
- new bersion (0.51.1)

* Tue Apr 29 2025 Anton Midyukov <antohami@altlinux.org> 0.50.0-alt1
- new bersion (0.50.0)

* Sat Nov 23 2024 Anton Midyukov <antohami@altlinux.org> 0.49.0-alt1
- new version (0.49.0)

* Sat Jul 27 2024 Anton Midyukov <antohami@altlinux.org> 0.48.1-alt1
- new version (0.48.1)

* Wed Jul 10 2024 Anton Midyukov <antohami@altlinux.org> 0.48.0-alt1
- new version (0.48.0) with rpmgs script

* Sat Apr 27 2024 Anton Midyukov <antohami@altlinux.org> 0.47.0-alt1
- new version (0.47.0) with rpmgs script

* Thu Feb 08 2024 Anton Midyukov <antohami@altlinux.org> 0.46.0-alt1
- new version (0.46.0) with rpmgs script

* Fri Nov 10 2023 Anton Midyukov <antohami@altlinux.org> 0.45.0-alt1
- new version (0.45.0) with rpmgs script

* Mon Aug 14 2023 Anton Midyukov <antohami@altlinux.org> 0.44.0-alt1
- new version (0.44.0) with rpmgs script

* Fri Jul 07 2023 Anton Midyukov <antohami@altlinux.org> 0.42.2-alt1
- new version (0.42.2) with rpmgs script

* Mon Jul  3 2023 Artyom Bystrov <arbars@altlinux.org> 0.31.1-alt1.1
- Fix build on GCC13

* Wed Aug 25 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 0.31.1-alt1
- Updated to upstream version 0.31.1.

* Tue Aug 03 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 0.31.0-alt1
- Updated to upstream version 0.31.0.

* Tue Mar 16 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 0.27.1-alt1
- Updated to upstream version 0.27.1.

* Wed Feb 03 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 0.26.0-alt1
- Updated to upstream version 0.26.0.

* Mon Oct 26 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.25.0-alt1
- Updated to upstream version 0.25.0.

* Mon Aug 31 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.24.1-alt1
- Updated to upstream version 0.24.1.

* Fri Jul 10 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.23.0-alt1
- Updated to upstream version 0.23.0.

* Thu Jun 04 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.22.0-alt1
- Updated to upstream version 0.22.0.

* Mon Apr 13 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 0.20.2-alt1
- Updated to upstream version 0.20.2.

* Mon Sep 02 2019 Aleksei Nikiforov <darktemplar@altlinux.org> 0.18.1-alt1
- Updated to upstream version 0.18.1.

* Wed Jul 24 2019 Ivan A. Melnikov <iv@altlinux.org> 0.17.1-alt2
- Fix build on mipsel.

* Thu Jul 04 2019 Aleksei Nikiforov <darktemplar@altlinux.org> 0.17.1-alt1
- Updated to upstream version 0.17.1.

* Tue Feb 19 2019 Egor Zotov <egorz@altlinux.org> 0.15.1-alt1
- Updated to upstream version 0.15.1.

* Wed Jan 24 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.11.2-alt1
- Updated to upstream version 0.11.2.

* Thu Jun 08 2017 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.9.2-alt1
- Updated to 0.9.2.

* Wed Feb 22 2017 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.9.1-alt1
- Updated to 0.9.1.

* Thu Dec 22 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.9.0-alt1
- Updated to 0.9.0.

* Thu Sep 01 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.6.1-alt1
- Updated to 0.6.1.

* Mon Jun 27 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.5.3-alt1
- Updated to 0.5.3.

* Thu Jun 02 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.5.2-alt1
- Updated to 0.5.2.

* Wed May 04 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.5.0-alt1
- Updated to 0.5.0.

* Wed Mar 30 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.0.1-alt1
- Initial build.
