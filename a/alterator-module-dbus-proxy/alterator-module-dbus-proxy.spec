%define _unpackaged_files_terminate_build 1

%def_enable check

Name: alterator-module-dbus-proxy
Version: 0.1.0
Release: alt1
Summary: D-Bus proxy module for alterator-manager
Group: System/Configuration/Other
License: GPL-2.0-only
Url: https://altlinux.space/vladislavpetrukhin/alterator-module-dbus-proxy
Vcs: https://altlinux.space/vladislavpetrukhin/alterator-module-dbus-proxy

Source0: %name-%version.tar

Requires: alterator-manager >= 0.2.0

BuildRequires: cmake
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(libtoml)
BuildRequires: alterator-manager-devel >= 0.2.0
%if_enabled check
BuildRequires: ctest
%endif

%description
D-Bus proxy module for alterator-manager. It exposes methods, properties and
signals of existing D-Bus services through declarative TOML backend files,
without requiring a separate module for each service.

The module obtains interface definitions from the target service at runtime,
supports individual member selection or exporting an entire interface, and
forwards property change notifications. It can access both system and session
buses and provides per-member polkit authorization in system mode.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
%cmakeinstall_std

%check
%ctest

%files
%_prefix/libexec/alterator/dbus_proxy.so

%changelog
* Fri Dec 04 2026 Vladislav Petrukhin <vladp@altlinux.org> 0.1.0-alt1
- Initial build.

