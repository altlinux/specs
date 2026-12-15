%define rname kmime

Name: kf6-%rname
Version: 6.33.0
Release: alt1
%K6init

Group: Graphical desktop/KDE
Summary: KMime Library
Url: http://www.kde.org
License: LGPL-2.0-or-later

Source: %rname-%version.tar

BuildRequires(pre): rpm-build-kf6
BuildRequires: extra-cmake-modules qt6-base-devel qt6-tools-devel
BuildRequires: boost-devel-headers
BuildRequires: kf6-ktextaddons-devel
BuildRequires: kf6-kcodecs-devel kf6-ki18n-devel

%description
%summary.

%package common
Summary: %name common package
Group: System/Configuration/Other
BuildArch: noarch
Requires: kf6-filesystem
Provides: kmime-common = 26.08
Obsoletes: kmime-common < 26.08
%description common
%name common package

%package devel
Group: Development/KDE and QT
Summary: Development files for %name
Provides: kmime-devel = 26.08
Obsoletes: kmime-devel < 26.08
%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package -n libkf6mime
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
Obsoletes: libkpim6mime < 26.08
%description -n libkf6mime
%name library


%prep
%setup -n %rname-%version

%build
%K6build

%install
%K6install
%find_lang %name --with-kde --all-name
%K6find_qtlang %name --all-name

%files common -f %name.lang
%doc LICENSES/*
%_datadir/qlogging-categories6/*.*categories

%files devel
%_K6inc/KMime/
%_K6link/lib*.so
%_K6lib/cmake/K*Mime/
#%_K6archdata/mkspecs/modules/qt_KMime.pri

%files -n libkf6mime
%_K6lib/libKF6Mime.so.*

%changelog
* Mon Dec 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.33.0-alt1
- new version

* Mon Nov 16 2026 Sergey V Turchin <zerg@altlinux.org> 6.32.0-alt1
- new version

* Wed Oct 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.31.0-alt2
- merge p11 changes

* Wed Oct 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.30.0-alt3
- reduce minimum KF dependency

* Mon Oct 12 2026 Sergey V Turchin <zerg@altlinux.org> 6.31.0-alt1
- new version

* Wed Sep 23 2026 Sergey V Turchin <zerg@altlinux.org> 6.30.0-alt2
- fix obsoletes

* Thu Sep 17 2026 Sergey V Turchin <zerg@altlinux.org> 6.30.0-alt1
- new version
- moved from kmime

* Thu Jul 09 2026 Sergey V Turchin <zerg@altlinux.org> 26.04.3-alt1
- new version

* Fri May 08 2026 Sergey V Turchin <zerg@altlinux.org> 26.04.1-alt1
- new version

* Thu Mar 05 2026 Sergey V Turchin <zerg@altlinux.org> 25.12.3-alt1
- new version

* Fri Feb 06 2026 Sergey V Turchin <zerg@altlinux.org> 25.12.2-alt1
- new version

* Fri Jan 16 2026 Sergey V Turchin <zerg@altlinux.org> 25.12.1-alt1
- new version

* Tue Nov 18 2025 Sergey V Turchin <zerg@altlinux.org> 25.08.3-alt1
- new version

* Fri Oct 10 2025 Sergey V Turchin <zerg@altlinux.org> 25.08.2-alt1
- new version

* Tue Sep 16 2025 Sergey V Turchin <zerg@altlinux.org> 25.08.1-alt1
- new version

* Thu Jul 24 2025 Sergey V Turchin <zerg@altlinux.org> 25.04.3-alt1
- new version

* Fri Jun 06 2025 Sergey V Turchin <zerg@altlinux.org> 25.04.2-alt1
- new version

* Mon May 12 2025 Sergey V Turchin <zerg@altlinux.org> 25.04.1-alt1
- new version

* Thu Apr 17 2025 Sergey V Turchin <zerg@altlinux.org> 25.04.0-alt1
- new version

* Fri Mar 07 2025 Sergey V Turchin <zerg@altlinux.org> 24.12.3-alt1
- new version

* Wed Feb 12 2025 Sergey V Turchin <zerg@altlinux.org> 24.12.2-alt1
- new version

* Thu Jan 09 2025 Sergey V Turchin <zerg@altlinux.org> 24.12.1-alt1
- new version

* Thu Nov 14 2024 Sergey V Turchin <zerg@altlinux.org> 24.08.3-alt1
- new version

* Fri Oct 25 2024 Sergey V Turchin <zerg@altlinux.org> 24.08.2-alt1
- new version

* Wed Sep 25 2024 Sergey V Turchin <zerg@altlinux.org> 24.08.1-alt1
- new version

* Mon Sep 09 2024 Sergey V Turchin <zerg@altlinux.org> 24.08.0-alt1
- new version

* Wed Aug 21 2024 Sergey V Turchin <zerg@altlinux.org> 24.05.2-alt1
- initial build

