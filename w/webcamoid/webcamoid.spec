%define subname		avkys
%define major	10.0
%define libname lib%name

Name: webcamoid
Version: %major.0
Release: alt1

Summary: A webcam funny video tool

Group: Video
License: GPL-3.0-or-later
Url: https://github.com/hipersayanX/webcamoid
ExcludeArch: %ix86

Packager: Alexei Mezin <alexvm@altlinux.ru>

# Source-url: https://github.com/webcamoid/webcamoid/archive/%version.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-qt6
BuildRequires: rpm-build-cmake


BuildRequires: qt6-base-devel
BuildRequires: qt6-svg-devel
BuildRequires: qt6-multimedia-devel

BuildRequires: pkgconfig(libavdevice)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libv4l2)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(libuvc)
BuildRequires: pkgconfig(libpulse-simple)
BuildRequires: pkgconfig(libkmod)
BuildRequires: pkgconfig(libpcre)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libswresample)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libpostproc)
BuildRequires: pipewire-libs-devel liborc-devel libalsa-devel

Requires: %libname = %EVR
# QML modules are imported from qrc resources, so autodep can't detect them
Requires: libqt6-qmlcore
Requires: libqt6-labssettings
Requires: libqt6-quickcontrols2
Requires: libqt6-quickcontrols2basic
Requires: libqt6-quicklayouts
Requires: libqt6-quickshapes
Requires: libqt6-multimediaquick

%description
Webcamoid is a full featured webcam capture application.
Features:
    * Take pictures and record videos with the webcam.
    * Manages multiple webcams.
    * Written in C++/Qt.
    * Custom controls for each webcam.
    * Add funny effects to the webcam.
    * +60 effects available.
    * Effects with live previews.
    * Translated to many languages.
    * Use custom network and local files as capture devices.
    * Capture from desktop.

%package -n %libname
Summary: The webcamoid library
Group: System/Libraries

%description -n %libname
This package contains the library for webcamoid.

%package -n %libname-devel
Summary: Headers for developing programs that will use avkys lib
Group: Development/C++
Requires: %libname = %EVR

%description -n %libname-devel
This package contains the headers that programmers will need to develop
applications which will use avkys library as webcamoid.

%prep
%setup
sed -i -e 's|/qt/qml|/qt6/qml|' -e 's|/qt/plugins|/qt6/plugins|' CMakeLists.txt libAvKys/cmake/ProjectCommons.cmake

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc AUTHORS TODO README.md
%_bindir/webcamoid
%_desktopdir/webcamoid.desktop
%_iconsdir/hicolor/*/apps/webcamoid.*
%_man1dir/webcamoid.1*
%_qt6_plugindir/avkys/
%_datadir/licenses/webcamoid/COPYING
%_datadir/metainfo/io.github.webcamoid.Webcamoid.metainfo.xml

%files -n %libname
%_libdir/lib%subname.so.*
# datadir/licenses/avkys/COPYING

%files -n %libname-devel
%_libdir/*.so

%changelog
* Tue Dec 08 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.0-alt1
- new version 10.0.0
- add runtime dependency for the bundled QtMultimedia QML module.
- add runtime dependencies for QML modules embedded in resources.
- replace BuildRequires: cmake with rpm-build-cmake.

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 9.4.0-alt1
- new version 9.4.0
- add BR: qt6-multimedia-devel (new qtcamera/qtscreen plugins)
- upstream moved most video effects to the OpenGL ES pipeline and dropped
  AudioGen, GStreamer, VLC and JACK backends: drop their BuildRequires

* Mon Jun 29 2026 Vitaly Lipatov <lav@altlinux.ru> 9.3.0-alt2
- add missing QML module deps libqt6-qmlcore, libqt6-labssettings (ALT bug 59028)

* Tue Mar 10 2026 Vitaly Lipatov <lav@altlinux.ru> 9.3.0-alt1
- new version 9.3.0
- exclude i586 build (SIMD intrinsics fail on i586 target)

* Sun Feb 02 2025 Vitaly Lipatov <lav@altlinux.ru> 9.2.3-alt1
- new version 9.2.3
- the project switched to Qt6 since 9.2.0

* Tue Sep 19 2023 Artyom Bystrov <arbars@altlinux.org> 9.1.1-alt1
- New version

* Thu Feb 24 2022 Alexei Mezin <alexvm@altlinux.org> 9.0.0-alt1
- New version

* Sat Dec 11 2021 Alexei Mezin <alexvm@altlinux.org> 8.8.0-alt2
- Minor fixes in src

* Mon Jul 05 2021 Vitaly Lipatov <lav@altlinux.ru> 8.8.0-alt1
- new version 8.8.0 (with rpmrb script)

* Sun Jul 04 2021 Vitaly Lipatov <lav@altlinux.ru> 8.7.1-alt1
- initial build for ALT Sisyphus

* Tue Feb 18 2020 umeabot <umeabot> 8.7.1-2.mga8
+ Revision: 1539656
- Mageia 8 Mass Rebuild

* Wed Dec 11 2019 zezinho <zezinho> 8.7.1-1.mga8
+ Revision: 1465959
- imported package webcamoid

