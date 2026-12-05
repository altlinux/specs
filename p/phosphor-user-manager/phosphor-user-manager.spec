Name: phosphor-user-manager
Version: 0.1
Release: alt3.git19c0883.2

Summary: Tools for working with LDAP and CA certificates
License: Apache-2.0
Group: Other
URL: https://github.com/openbmc/phosphor-user-manager
VCS: https://github.com/openbmc/phosphor-user-manager.git

Source: %name-%version.tar

Patch:  add_dbus_config_and_systemd_unit_file.patch
Patch1: 0001-test-fix-gmock-deprecation-and-nodiscard-warnings.patch

BuildRequires(pre): rpm-macros-meson

BuildRequires: boost-filesystem-devel
BuildRequires: cereal-devel
BuildRequires: cmake gcc-c++
BuildRequires: libphosphor-dbus-interfaces-devel
BuildRequires: libphosphor-logging-devel
BuildRequires: libldap-devel
BuildRequires: libsdbusplus-devel
BuildRequires: nlohmann-json-devel
BuildRequires: meson
BuildRequires: libpam0-devel
BuildRequires: boost-asio-devel

Requires: phosphor-certificate-manager

%description
%summary.

%prep
%setup
%autopatch -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%_bindir/phosphor-ldap-conf
%_bindir/phosphor-user-manager
%_unitdir/multi-user.target.wants/phosphor-certificate-manager@nslcd.service
%_unitdir/xyz.openbmc_project.User.Manager.service
%_datadir/dbus-1/system.d/phosphor-nslcd-cert-config.conf
%_datadir/dbus-1/system.d/xyz.openbmc_project.User.Manager.conf
%_datadir/phosphor-certificate-manager/nslcd

%changelog
* Mon Nov 9 2026 Anatoly Mukosey <mukav@altlinux.org> 0.1-alt3.git19c0883.2
- Add patch fixing gmock deprecation and nodiscard warnings.

* Wed Jun 26 2026 Anatoly Mukosey <mukav@altlinux.org> 0.1-alt3.git19c0883.1
- New snapshot.

* Thu Mar 10 2026 Anatoly Mukosey <mukav@altlinux.org> 0.1-alt2.git34e6ccd.1
- Added dbus config and systemd unit file.

* Thu Dec 04 2025 Ulysses Apokin <ulysses@altlinux.org> 0.1-alt1.git34e6ccd
- Initial build for Sisyphus.
