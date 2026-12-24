%define _unpackaged_files_terminate_build 1

Name: alterator-framework
Version: 0.1.5
Release: alt1

Summary: Qt 6-based host application for Alterator QML modules
License: %gpl3only
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/alterator-framework

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake rpm-build-licenses

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: qt6-base-devel
BuildRequires: qt6-declarative-devel
BuildRequires: qt6-svg-devel
BuildRequires: qt6-tools

Requires: %name-filesystem = %EVR
Requires: qt6-translations
Requires: qt6-svg
Requires: libqt6-quickcontrols2
Requires: libqt6-quicklayouts
Requires: libqt6-quickdialogs2
Requires: alterator-application-framework >= 0.1.1
Requires: alterator-interface-framework
Requires: alterator-module-backend3 >= 0.4.0-alt1

%description
Qt 6-based host application for Alterator modules.

It loads UI modules written in QML and connects them to backend3 over D-Bus.

%package filesystem
Summary: Common directories for Alterator Framework modules
Group: System/Configuration/Other
BuildArch: noarch

%description filesystem
Shared directories for Alterator Framework and its modules.

%prep
%setup -q

%build
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DALTERATOR_FRAMEWORK_VERSION=%version
%cmake_build

%install
%cmakeinstall_std

install -d %buildroot%_datadir/alterator-framework/modules


%files
%_bindir/alterator-framework
%_libdir/libalterator-framework-core.so*
%dir %_datadir/alterator-framework/ts
%dir %_qt6_qmldir/AlteratorFramework
%_qt6_qmldir/AlteratorFramework/*
%_datadir/alterator-framework/ts/*.qm
%_datadir/applications/alterator-framework.desktop
%_datadir/icons/hicolor/scalable/apps/alterator-framework.svg
%doc README.md LICENSE

%files filesystem
%dir %_datadir/alterator-framework
%dir %_datadir/alterator-framework/modules


%changelog
* Wed Dec 23 2026 Oleg Chagaev <nexi@altlinux.org> 0.1.5-alt1
- Add the BackendFile QML helper and bump the Framework API to 1.6.
- Add support for backend3 row replies and require alterator-module-backend3 >= 0.4.0-alt1.
- Declare missing Qt runtime dependencies.
- Split shared module directories into alterator-framework-filesystem.
- Require alterator-application-framework >= 0.1.1.

* Wed Nov 18 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.4-alt2
- Bump the alterator-module-backend3 version to reduce the risk
  of vulnerabilities in backends.

* Tue Oct 20 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.4-alt1
- Add timeout property to BackendOperation (thx Oleg Chagaev).
- Bump API version to 1.5 (thx Oleg Chagaev).

* Wed Sep 16 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.3-alt1
- New features (thx Oleg Chagaev):
  + Add toText() and toObject() helpers to BackendUiData.
  + Improve option handling and support custom value and text roles.
- Fix (thx Oleg Chagaev):
  + Replace hyphens with underscores in generated D-Bus paths and interfaces.
- Bump API version to 1.4 (thx Oleg Chagaev).

* Mon Mar 23 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.2-alt1
- New features (thx Oleg Chagaev):
  + Add DesktopListView.qml component for native desktop-style scrolling.
- Fix (thx Oleg Chagaev):
  + QDBusArgument "write from read-only object" warning.
- Bump API version to 1.2 (thx Oleg Chagaev).

* Thu Feb 26 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.1-alt1
- New features (thx Oleg Chagaev):
  + executor backend support;
  + single-instance module activation;
  + module API version check;
  + new QML components (FeedbackPopup, BackendUiData);
  + backendCommand enhancement.

* Mon Jan 19 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.0-alt1
- Init build for Sisyphus (thx Oleg Chagaev).

