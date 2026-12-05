# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%global pseudouser _bmcweb

Name: bmcweb
Version: 1.0
Release: alt2.gitf917a46.2

Summary: A do everything Redfish, KVM, GUI, and DBus webserver for OpenBMC
License: Apache-2.0
Group: Other
URL: https://github.com/openbmc/bmcweb
VCS: https://github.com/openbmc/bmcweb.git

Source: %name-%version.tar

Patch:  0001-PATCH-fix-bmcweb-installation-path.patch
Patch1: 0002-PATCH-Fix-pam-rules-for-alt-OS.patch
Patch2: 0003-PATCH-Add-boost_url-and-boost_process-link-flags.patch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-webserver-common
BuildRequires(pre): webserver-common

BuildRequires: boost-asio-devel
BuildRequires: boost-beast-devel
BuildRequires: boost-devel-headers
BuildRequires: boost-filesystem-devel
BuildRequires: boost-url
BuildRequires: cli11-devel
BuildRequires: gcc-c++
BuildRequires: libnghttp2-devel
BuildRequires: libpam0-devel
BuildRequires: libssl-devel
BuildRequires: libsdbusplus-devel
BuildRequires: libsystemd-devel
BuildRequires: libtinyxml2-devel
BuildRequires: meson
BuildRequires: nlohmann-json-devel
BuildRequires: zlib-devel
BuildRequires: libzstd-devel
BuildRequires: cmake

%filter_from_requires /bmcwebd/d
%filter_from_requires /common-account/d
%filter_from_requires /common-auth/d
%filter_from_requires /common-password/d

# Failed to build
ExcludeArch: %ix86

%description
The webserver implements a few distinct interfaces:

- DBus event websocket. Allows registering on changes to specific dbus
  paths, properties, and will send an event from the websocket if those
  filters match.
- OpenBMC DBus REST api. Allows direct, low interference, high fidelity
  access to dbus and the objects it represents.
- Serial: A serial websocket for interacting with the host serial console
  through websockets.
- Redfish: A protocol compliant, DBus to Redfish translator.
- KVM: A websocket based implementation of the RFB (VNC) frame buffer
  protocol intended to mate to webui-vue to provide a complete KVM
  implementation.

%prep
%setup
%autopatch -p1

#Enabled the following to support firmware update and logging over Redfish:
# * redfish-updateservice-use-dbus - route UpdateService through the Software.Update
#   D-Bus interface instead of dropping images into /tmp/images
# * http-body-limit=512 - allow large firmware image uploads (up to 512 MiB)
# * redfish-dbus-log - expose D-Bus event logs via Redfish LogServices
%build
%meson \
        -Dredfish-updateservice-use-dbus=enabled \
        -Dhttp-body-limit=512 \
        -Dredfish-dbus-log=enabled
%meson_build

%install
%meson_install
mkdir -p %buildroot%_localstatedir/%name

%pre
# Additional groups for bmcweb auth mechanism
groupadd -r -f redfish >/dev/null 2>&1 ||:
groupadd -r -f priv-admin >/dev/null 2>&1 ||:
groupadd -r -f priv-operator >/dev/null 2>&1 ||:
groupadd -r -f priv-user >/dev/null 2>&1 ||:

groupadd -r -f %pseudouser >/dev/null 2>&1 ||:
groupadd -r -f _webserver >/dev/null 2>&1 ||:
useradd -M -r -g %pseudouser -G _webserver -c 'OpenBMC bmcweb' \
	-s /bin/false -d %_localstatedir/%name %pseudouser >/dev/null 2>&1 ||:

%files
%_sysconfdir/pam.d/%name
%_bindir/%name
%_datadir/%name
%attr(2775,root,%pseudouser) %_localstatedir/%{name}
%_unitdir/%name.service
%_unitdir/%name.socket

%changelog
* Fri Nov 13 2026 Anatoly Mukosey <mukav@altlinux.org> 1.0-alt2.gitf917a46.2
- Enabled support for firmware update and logging over Redfish.

* Mon Jun 29 2026 Anatoly Mukosey <mukav@altlinux.org> 1.0-alt2.gitf917a46.1
- New snapshot.

* Tue Mar 31 2026 Anatoly Mukosey <mukav@altlinux.org> 1.0-alt1.git5fe4ef3.1
- Initial build for Sisyphus.
