# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: phosphor-net-ipmid
Version: 1.0.0
Release: alt1.git58b1406.1

Summary: Phosphor Network IPMI Daemon
License: Apache-2.0
Group: Other
URL: https://github.com/openbmc/phosphor-net-ipmid
VCS: https://github.com/openbmc/phosphor-net-ipmid.git

Source: %name-%version.tar

Patch:  0001-Fix-missing-dependencies-in-test-meson.build.patch

BuildRequires(pre): rpm-macros-meson

BuildRequires: gcc-c++
BuildRequires: meson

BuildRequires: cli11-devel
BuildRequires: libphosphor-dbus-interfaces-devel
BuildRequires: phosphor-host-ipmid-devel
BuildRequires: pkgconfig(phosphor-logging)
BuildRequires: pkgconfig(sdbusplus)

%description
Daemon to support IPMI protocol over network (RMCP/RMCP+).
Provides out-of-band IPMI LAN access, session management,
and Serial Over LAN (SOL) for OpenBMC.

# Initial stage. Prepare sources
%prep
%setup
%autopatch -p1

%build
# Enable dynamic sensors so IPMI SDRs are populated from D-Bus sensor objects
# instead of static JSON, allowing on-board and runtime sensors exposed on
# D-Bus to be reported via IPMI (e.g. ipmitool sdr).
%meson -Dphosphor-host-ipmid:dynamic-sensors=enabled
%meson_build

%install
%meson_install

%files
%_bindir/netipmid
%_unitdir/phosphor-ipmi-net@.socket
%_unitdir/phosphor-ipmi-net@.service

%changelog
* Fri Nov 13 2026 Anatoly Mukosey <mukav@altlinux.org> 1.0.0-alt1.git58b1406.1
- Initial build for Sisyphus.
