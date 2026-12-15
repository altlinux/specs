%define rname kio

%def_enable streebog
%define sover 0
%define libkuriikwsfiltereng_private libkuriikwsfiltereng_private%sover

Name: kf6-%rname
Version: 6.33.0
Release: alt1
%K6init no_altplace

Group: System/Libraries
Summary: KDE Frameworks 6 network transparent access to files and data
Url: http://www.kde.org
License: LGPL-2.0-or-later

Requires: kf6-kded

Source: %rname-%version.tar
Source10: add-ru.po
Patch1: alt-def-trash.patch
Patch2: alt-kio-help-fallback.patch
Patch3: alt-copy-first.patch
Patch4: alt-soname.patch
Patch5: alt-crash.patch
Patch6: alt-ftp-list-fallback.patch
#
Patch10: alt-streebog-support.patch
Patch11: alt-kreslimit-integration.patch

BuildRequires(pre): rpm-build-kf6
BuildRequires: qt6-tools-devel qt6-declarative-devel qt6-5compat-devel
BuildRequires: docbook-style-xsl extra-cmake-modules
BuildRequires: libxslt-devel xsltproc zlib-devel
BuildRequires: libacl-devel libattr-devel libkrb5-devel
BuildRequires: libmount-devel libblkid-devel
BuildRequires: kf6-karchive-devel kf6-kauth-devel kf6-kbookmarks-devel kf6-kcodecs-devel
BuildRequires: kf6-kcompletion-devel kf6-kconfig-devel kf6-kconfigwidgets-devel kf6-kcoreaddons-devel
BuildRequires: kf6-kdbusaddons-devel kf6-kdoctools kf6-kdoctools-devel kf6-kglobalaccel-devel
BuildRequires: kf6-kguiaddons-devel kf6-ki18n-devel kf6-kiconthemes-devel kf6-kitemviews-devel
BuildRequires: kf6-kjobwidgets-devel kf6-knotifications-devel kf6-kservice-devel kf6-ktextwidgets-devel
BuildRequires: kf6-kwallet-devel kf6-kwidgetsaddons-devel kf6-kwindowsystem-devel kf6-kxmlgui-devel
BuildRequires: kf6-solid-devel kf6-sonnet-devel kf6-attica-devel kf6-kcrash-devel kf6-kcolorscheme-devel
BuildRequires: kf6-kded-devel

%description
This framework implements almost all the file management functions you
will ever need. In fact, the KDE file manager (Dolphin) and the KDE
file dialog also uses this to provide its network-enabled file management.

%package common
Summary: %name common package
Group: System/Configuration/Other
BuildArch: noarch
Requires: kde-common
%description common
%name common package

%package devel
Group: Development/KDE and QT
Summary: Development files for %name
Requires: qt6-base-devel
Requires: kf6-kbookmarks-devel kf6-kcompletion-devel kf6-kconfig-devel kf6-kcoreaddons-devel
Requires: kf6-kitemviews-devel kf6-kjobwidgets-devel kf6-kservice-devel kf6-kxmlgui-devel kf6-solid-devel
Requires: kf6-kwindowsystem-devel kf6-kcrash-devel kf6-kdbusaddons-devel kf6-kcolorscheme-devel
%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package -n %libkuriikwsfiltereng_private
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
%description -n %libkuriikwsfiltereng_private
KF6 library

%package -n libkf6kiocore
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
%description -n libkf6kiocore
KF6 library

%package -n libkf6kiogui
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
#Requires: switcheroo-control
%description -n libkf6kiogui
KF6 library

%package -n libkf6kiowidgets
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
%description -n libkf6kiowidgets
KF6 library

%package -n libkf6kiofilewidgets
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
%description -n libkf6kiofilewidgets
KF6 library

%package -n libkf6kiontlm
Group: System/Libraries
Summary: KF6 library
Requires: %name-common
%description -n libkf6kiontlm
KF6 library

%prep
%setup -n %rname-%version
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
#%patch5 -p1
#%patch6 -p1
#
%if_enabled streebog
%patch10 -p2 -b .streebog
%endif
%patch11 -p1

msgcat --use-first %SOURCE10 po/ru/kio6.po > po/ru/kio6.po.tmp
cat po/ru/kio6.po.tmp >po/ru/kio6.po
rm -f po/ru/kio6.po.tmp


%build
%K6build \
%if_enabled streebog
	-DEXTRA_CRYPTO:BOOL=ON \
%endif
	#

%install
%K6install
%K6install_move data doc kconf_update kdevappwizard kdevfiletemplates
%find_lang %name --with-kde --all-name
%K6find_qtlang %name --all-name
mkdir -p %buildroot/%_K6data/kio/servicemenus/

%files common -f %name.lang
%doc LICENSES/* README.md
%dir %_K6data/kio/
%dir %_K6data/kio/servicemenus/
%dir %_K6data/kf6/searchproviders/
%_datadir/qlogging-categories6/*.*categories

%files
#%config(noreplace) %_K6xdgconf/*
%_bindir/*6
%_K6bin/*6
%_K6exec/*
%_K6plug/kf6/*
%_K6xdgapp/*.desktop
%_K6data/kf6/searchproviders/*.desktop
%_K6dbus_srv/*.service

%files devel
%_K6plug/designer/*.so
%_K6inc/KIO*/
%_K6link/lib*.so
%_K6lib/cmake/KF6KIO
%_K6data/kdevappwizard/templates/*io*

%files -n %libkuriikwsfiltereng_private
%_K6lib/libkuriikwsfiltereng_private.so.*
%_K6lib/libkuriikwsfiltereng_private.so.%sover
%files -n libkf6kiocore
%_K6lib/libKF6KIOCore.so.*
%files -n libkf6kiogui
%_K6lib/libKF6KIOGui.so.*
%files -n libkf6kiowidgets
%_K6lib/libKF6KIOWidgets.so.*
%files -n libkf6kiofilewidgets
%_K6lib/libKF6KIOFileWidgets.so.*


%changelog
* Mon Dec 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.33.0-alt1
- new version

* Thu Dec 10 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.32.0-alt3
- update

* Wed Nov 18 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.32.0-alt2
- update

* Mon Nov 16 2026 Sergey V Turchin <zerg@altlinux.org> 6.32.0-alt1
- new version

* Thu Oct 29 2026 Sergey V Turchin <zerg@altlinux.org> 6.31.0-alt2
- add fix against KDE BUG #492660 (closes: 61243)
- fix ftp listing (closes: 61241)

* Mon Oct 12 2026 Sergey V Turchin <zerg@altlinux.org> 6.31.0-alt1
- new version

* Mon Sep 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.30.0-alt1
- new version

* Sun Aug 30 2026 Sergey V Turchin <zerg@altlinux.org> 6.29.0-alt1
- new version

* Tue Jul 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.28.0-alt1
- new version

* Tue Jun 16 2026 Sergey V Turchin <zerg@altlinux.org> 6.27.0-alt1
- new version

* Mon May 11 2026 Sergey V Turchin <zerg@altlinux.org> 6.26.0-alt1
- new version

* Mon Apr 13 2026 Sergey V Turchin <zerg@altlinux.org> 6.25.0-alt1
- new version

* Fri Mar 20 2026 Sergey V Turchin <zerg@altlinux.org> 6.24.0-alt1
- new version

* Mon Feb 16 2026 Sergey V Turchin <zerg@altlinux.org> 6.23.0-alt1
- new version

* Thu Jan 22 2026 Sergey V Turchin <zerg@altlinux.org> 6.22.1-alt1
- new version

* Wed Jan 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.22.0-alt1
- new version

* Mon Dec 22 2025 Sergey V Turchin <zerg@altlinux.org> 6.21.0-alt1
- new version

* Thu Nov 20 2025 Sergey V Turchin <zerg@altlinux.org> 6.20.0-alt1
- new version

* Mon Oct 20 2025 Sergey V Turchin <zerg@altlinux.org> 6.19.1-alt1
- new version

* Fri Oct 17 2025 Sergey V Turchin <zerg@altlinux.org> 6.19.0-alt1
- new version

* Mon Sep 15 2025 Sergey V Turchin <zerg@altlinux.org> 6.18.0-alt1
- new version

* Thu Sep 11 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.17.0-alt2
- reintroduce the streebog suppor

* Mon Aug 25 2025 Sergey V Turchin <zerg@altlinux.org> 6.17.0-alt1
- new version
- temporary disable streebog support

* Mon Aug 04 2025 Sergey V Turchin <zerg@altlinux.org> 6.16.0-alt1
- new version

* Mon Jul 07 2025 Sergey V Turchin <zerg@altlinux.org> 6.15.0-alt1
- new version

* Tue May 27 2025 Sergey V Turchin <zerg@altlinux.org> 6.14.0-alt3
- fix crash (closes: 54392)

* Tue May 27 2025 Sergey V Turchin <zerg@altlinux.org> 6.14.0-alt2
- fix crash (closes: 54392)

* Wed May 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.14.0-alt1
- new version

* Mon Apr 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.13.0-alt1
- new version

* Mon Mar 17 2025 Sergey V Turchin <zerg@altlinux.org> 6.12.0-alt1
- new version

* Thu Mar 06 2025 Daniil-Viktor Ratkin <krf10@altlinux.org> 6.11.0-alt3
- fix streebog patch

* Thu Feb 27 2025 Sergey V Turchin <zerg@altlinux.org> 6.11.0-alt2
- fix russian translation

* Fri Feb 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.11.0-alt1
- new version

* Mon Jan 13 2025 Sergey V Turchin <zerg@altlinux.org> 6.10.0-alt1
- new version

* Mon Dec 16 2024 Sergey V Turchin <zerg@altlinux.org> 6.9.0-alt1
- new version

* Tue Dec 10 2024 Sergey V Turchin <zerg@altlinux.org> 6.8.0-alt2
- fix requires

* Mon Nov 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.8.0-alt1
- new version

* Fri Oct 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.7.0-alt1
- new version

* Fri Oct 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.6.0-alt1
- new version

* Wed Sep 04 2024 Sergey V Turchin <zerg@altlinux.org> 6.5.0-alt1
- new version

* Tue Aug 13 2024 Sergey V Turchin <zerg@altlinux.org> 6.4.0-alt1
- new version

* Tue Jun 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.3.0-alt1
- new version

* Mon May 13 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.0-alt1
- new version

* Mon Apr 15 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.0-alt1
- bump release

* Mon Apr 15 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.0-alt0
- initial build

