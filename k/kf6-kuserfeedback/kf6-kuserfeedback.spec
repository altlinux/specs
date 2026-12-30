%define rname kuserfeedback
%define abiversion 6

Name: kf6-%rname
Version: 6.33.0
Release: alt1
%K6init altplace

Summary: KDE Frameworks 6 user feedback library

License: MIT AND CC0-1.0 AND BSD-3-Clause
Group: System/Libraries
URL: https://invent.kde.org/frameworks/kuserfeedback
# Source-url: https://mirror.yandex.ru/fedora/linux/development/rawhide/Everything/source/tree/Packages/k/kf6-kuserfeedback-%version-1.fc46.src.rpm
Source: %name-%version.tar

BuildRequires(pre): rpm-build-kf6
BuildRequires: rpm-build-cmake gcc-c++ extra-cmake-modules >= 6.32.0
BuildRequires: qt6-base-devel >= 6.10.0 qt6-declarative-devel qt6-tools-devel
BuildRequires: flex bison /usr/bin/ctest

%description
KUserFeedback provides Qt libraries and QML bindings for collecting optional
application telemetry and targeted surveys, with control over contributed
information. This package contains translations and shared data.

%package -n libkf6userfeedback%abiversion
Summary: KDE Frameworks 6 user feedback shared libraries
Group: System/Libraries
Requires: %name >= %EVR

%description -n libkf6userfeedback%abiversion
Core and widget libraries for integrating optional user feedback into Qt 6
applications, including QML bindings.

%package -n libkf6userfeedback-devel
Summary: Development files for KDE Frameworks 6 user feedback
Group: Development/KDE and QT

%description -n libkf6userfeedback-devel
Headers and CMake configuration for developing applications with
KUserFeedback for Qt 6.

%prep
%setup

%build
%K6build \
    -DBUILD_TESTING=ON \
    -DENABLE_CONSOLE=OFF \
    -DENABLE_DOCS=OFF \
    -DENABLE_PHP=OFF \
    -DENABLE_PHP_UNIT=OFF

%install
%K6install
# Upstream installs console translations even with ENABLE_CONSOLE=OFF.
rm -f %buildroot%_datadir/locale/*/LC_MESSAGES/userfeedbackconsole6_qt.qm
%find_lang userfeedbackprovider6 --with-qt

%check
# Hasher has no OpenGL context; retain the OpenGL string parser tests.
LD_LIBRARY_PATH="$PWD/BUILD/bin" \
QT_QPA_PLATFORM=offscreen KUSERFEEBACK_SKIP_TESTOPENGLINFOSOURCE=1 \
    ctest --test-dir BUILD --output-on-failure

%files -f userfeedbackprovider6.lang
%doc README.md LICENSES

%_datadir/qlogging-categories6/org_kde_UserFeedback.categories

%files -n libkf6userfeedback%abiversion
%_K6qml/org/kde/userfeedback/
%_K6lib/libKF6UserFeedbackCore.so.%abiversion
%_K6lib/libKF6UserFeedbackCore.so.%abiversion.*
%_K6lib/libKF6UserFeedbackWidgets.so.%abiversion
%_K6lib/libKF6UserFeedbackWidgets.so.%abiversion.*

%files -n libkf6userfeedback-devel
%_K6inc/KUserFeedback/
%_K6inc/KUserFeedbackCore/
%_K6inc/KUserFeedbackWidgets/
%_K6link/libKF6UserFeedbackCore.so
%_K6link/libKF6UserFeedbackWidgets.so
%_K6lib/cmake/KF6UserFeedback/
%_libdir/qt6/mkspecs/modules/qt_KF6UserFeedback*.pri

%changelog
* Tue Dec 08 2026 Vitaly Lipatov <lav@altlinux.ru> 6.33.0-alt1
- new version 6.33.0

* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 6.32.0-alt1
- initial build for Sisyphus (closes: #52612)

