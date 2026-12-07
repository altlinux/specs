%define _unpackaged_files_terminate_build 1

%define commit 9cb708175b34bd15cda969b307c76dbc87b0aa74

Name: kcm-onboard
Version: 0.20260318
Release: alt1

Summary: KDE System Settings module for Onboard on-screen keyboard autostart

License: GPL-3.0-only
Group: Graphical desktop/KDE
Url: https://hub.mos.ru/rosa/kcm-onboard

# Source-url: https://hub.mos.ru/rosa/kcm-onboard/-/archive/%commit/kcm-onboard-%commit.tar.gz
Source: %name-%version.tar

%K6init

BuildRequires(pre): rpm-build-kf6
BuildRequires: rpm-build-cmake
BuildRequires: extra-cmake-modules
BuildRequires: gcc-c++
BuildRequires: qt6-base-devel qt6-declarative-devel
BuildRequires: kf6-kcoreaddons-devel
BuildRequires: kf6-kcmutils-devel
BuildRequires: kf6-kdeclarative-devel
BuildRequires: kf6-ki18n-devel
BuildRequires: kf6-kpackage-devel
BuildRequires: libX11-devel

Requires: onboard

%description
System Settings module to manage autostart of the Onboard virtual keyboard:
enable or disable autostart at login, remember the last keyboard position or
set it as a percentage of the screen size, and start the keyboard immediately.
Intended for kiosks and interactive panels. Onboard works only in X11 sessions.

%prep
%setup

%build
%K6build

%install
%K6install
%find_lang %name --all-name

%files -f %name.lang
%doc README.md LICENSE*.txt
%_bindir/onboard-autostart
%_K6plug/plasma/kcms/systemsettings/kcm_onboard.so
%_K6xdgapp/kcm_onboard.desktop

%changelog
* Tue Oct 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.20260318-alt1
- initial build for Sisyphus
