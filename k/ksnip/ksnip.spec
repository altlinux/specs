%define _unpackaged_files_terminate_build 1
%def_with check

Name: ksnip
Version: 1.10.1
Release: alt1

Summary: Screenshot and annotation tool
License: GPL-2.0-or-later
Group: Graphics
Url: https://github.com/ksnip/ksnip
VCS: https://github.com/ksnip/ksnip.git

Source: %name-%version.tar
Patch: %name-%version-alt.patch

Requires: icon-theme-hicolor

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: extra-cmake-modules
BuildRequires: kde6-kcolorpicker-devel
BuildRequires: kde6-kimageannotator-devel
BuildRequires: libX11-devel
BuildRequires: libxcb-devel
BuildRequires: qt6-base-devel
BuildRequires: qt6-svg-devel
BuildRequires: qt6-tools-devel

%if_with check
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib
%endif

%description
Ksnip is a Qt-based screenshot tool for capturing and annotating
windows, selected areas or entire screens.

%prep
%setup
%autopatch -p1

%build
%cmake -DBUILD_WITH_QT6=ON
%cmake_build

%install
%cmake_install
%find_lang ksnip --with-qt

%check
appstream-util validate-relax --nonet %buildroot%_datadir/metainfo/*.appdata.xml
desktop-file-validate %buildroot%_desktopdir/*.desktop

%files -f ksnip.lang
%_bindir/ksnip
%dir %_datadir/ksnip
%dir %_datadir/ksnip/translations
%lang(zh) %_datadir/ksnip/translations/ksnip_zh_Hant.qm
%_desktopdir/org.ksnip.ksnip.desktop
%_iconsdir/hicolor/scalable/apps/ksnip.svg
%_datadir/metainfo/org.ksnip.ksnip.appdata.xml

%changelog
* Thu Dec 24 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.10.1-alt1
- New version.
- Fix FTBFS after the removal of the Qt 5 builds of kImageAnnotator
  and kColorPicker by backporting Qt 6 support from upstream.
- Fix screenshot area selection across multiple monitors on X11 (upstream).
- Fix shifted screenshots on X11 with multiple
  monitors (Adam Spiers; Closes: 45864).
- Preserve native screenshot resolution when display scaling is enabled.
- Include the Traditional Chinese translation.

* Mon Aug 01 2022 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.10.0-alt1
- new version (1.10.0) with rpmgs script
- Remove patches merged to upstream

* Wed Dec 08 2021 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.9.2-alt1
- new version (1.9.2) with rpmgs script
- Update russian translation
- Add russian translation for desktop file

* Sun Nov 28 2021 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.9.1-alt2
- Add BR

* Tue Nov 23 2021 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.9.1-alt1
- new version (1.9.1) with rpmgs script

* Fri May 14 2021 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.8.2-alt1
- new version

* Fri Mar 12 2021 Evgeniy Kukhtinov <neurofreak@altlinux.org> 1.8.0-alt1
- Initial build in Sisyphus
