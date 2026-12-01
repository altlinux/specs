Name: toad
Version: 0.1.git20261116
Release: alt1

Summary: Simple task manager for KDE

License: GPL-3.0-or-later AND LGPL-2.1-or-later AND LGPL-2.0-or-later AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0
Group: Office
URL: https://invent.kde.org/utilities/toad
# Upstream has no releases or tags; use an immutable snapshot.
# Source-url: https://invent.kde.org/utilities/toad/-/archive/11dc1f32b07b80502a7347e28cfd0f4f172cfca0/toad-11dc1f32b07b80502a7347e28cfd0f4f172cfca0.tar.gz
Source: %name-%version.tar
Source1: toad-find-requires.py
Patch: static-qml-plugins.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ extra-cmake-modules python3-base
BuildRequires: qt6-base-devel qt6-declarative-devel
BuildRequires: kf6-kirigami-devel kf6-kirigami-addons-devel
BuildRequires: kf6-kcoreaddons-devel kf6-kconfig-devel kf6-ki18n-devel
BuildRequires: kf6-kitemmodels-devel kf6-kdbusaddons-devel
BuildRequires: kf6-kwindowsystem-devel kf6-qqc2-desktop-style-devel
# Needed for automatic ownership lookup of the dynamically loaded QML modules.
BuildRequires: kf6-kconfig kf6-qqc2-desktop-style
BuildRequires: kf6-kirigami kf6-kirigami-addons libkf6sonnetui

# Resolve runtime QML module owners where qml6 Provides are unavailable.
%global __find_requires /usr/bin/python3 %_builddir/%name-%version/toad-find-requires.py %_libdir/qt6/qml %_builddir/%name-%version/src/main.cpp /usr/lib/rpm/find-requires

%description
Tasks (Toad) is a simple to-do application for desktop and mobile.
It supports adding, editing, completing and deleting tasks, with
changes saved automatically.

%prep
%setup
%patch -p1
cp %SOURCE1 .

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF
%cmake_build

%install
%cmake_install
# Avoid the /usr/bin/tasks executable provided by cosmic-tasks.
mv %buildroot%_bindir/tasks %buildroot%_bindir/%name
sed -i 's/^Exec=tasks/Exec=toad/' %buildroot%_desktopdir/org.kde.tasks.desktop
sed -i 's|<binary>tasks</binary>|<binary>toad</binary>|' %buildroot%_datadir/metainfo/org.kde.tasks.metainfo.xml
# The internal modules are linked statically into the application.
rm -f %buildroot%_libdir/libui.a %buildroot%_libdir/libmodels.a \
    %buildroot%_libdir/libuiplugin.a %buildroot%_libdir/libmodelsplugin.a
rm -rf %buildroot%_libdir/qt6/qml/org/kde/tasks
# Keep embedded QML available to RPM's automatic dependency scanner.
mkdir -p %buildroot%_datadir/%name/qml
cp src/Main.qml src/ui/*.qml %buildroot%_datadir/%name/qml/
%find_lang %name

%files -f %name.lang
%doc README.md LICENSES
%_bindir/%name
%_desktopdir/org.kde.tasks.desktop
%_datadir/metainfo/org.kde.tasks.metainfo.xml
%_iconsdir/hicolor/scalable/apps/org.kde.tasks.svg
%_datadir/qlogging-categories6/tasks.categories
%_datadir/%name/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.1.git20261116-alt1
- initial build for Sisyphus (closes: #52034)

