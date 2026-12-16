Name: grommunio-admin-api
Version: 1.21
Release: alt1

Summary: Administration API and CLI for grommunio

License: AGPL-3.0-or-later
Group: System/Servers
Url: https://github.com/grommunio/admin-api
# Source-url: https://github.com/grommunio/admin-api/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: %name.sysusers.conf
Source2: README.ALT.md
Source3: README.ALT.ru.md
Patch0: %name-alt-service.patch
Patch1: %name-explicit-dbapi.patch

# Application-private Python modules are not public import providers.
AutoProv: no
BuildArch: noarch
BuildRequires(pre): rpm-macros-cmake rpm-macros-python3
BuildRequires: rpm-build-cmake rpm-build-python3 python3-module-yaml systemd-devel
# The upstream unit starts this application server.
Requires: /usr/bin/uwsgi

# Include imports inside functions used by CLI and API requests.
%set_python3_req_method strict
%add_python3_path %_datadir/%name
# crypt is the supported fallback on systems without legacycrypt.
%add_python3_req_skip legacycrypt requests_unixsocket
# Compatibility branches for OpenAPI < 0.19 and SQLAlchemy < 1.4 only.
%add_python3_req_skip openapi_core.wrappers.flask openapi_core.spec.shortcuts sqlalchemy.ext.declarative.api

%description
Administration API and command line interface for grommunio, including
management of gromox domains, users and mail stores.

%prep
%setup
%patch0 -p1
%patch1 -p1

%build
%cmake
%cmake_build

%install
%cmakeinstall_std
install -m644 %SOURCE2 %SOURCE3 .
# Keep administrator-editable upstream configuration under /etc.
mv %buildroot%_datadir/%name/config.yaml %buildroot%_sysconfdir/%name/
mv %buildroot%_datadir/%name/api-config.ini %buildroot%_sysconfdir/%name/
ln -s %_sysconfdir/%name/config.yaml %buildroot%_datadir/%name/config.yaml
ln -s %_sysconfdir/%name/api-config.ini %buildroot%_datadir/%name/api-config.ini
install -Dm644 %SOURCE1 %buildroot%_sysusersdir/%name.conf
# Appliance-wide sudo/polkit permissions are outside the API/CLI package.
rm -f %buildroot%_sysconfdir/sudoers.d/grommunio-sudo
rm -f %buildroot%_datadir/polkit-1/rules.d/10-grommunio.rules

%pre
%sysusers_create_package %name %SOURCE1

%post
%post_systemd_postponed %name.service %name.socket

%preun
%preun_systemd %name.service %name.socket

%files
%doc README.md README.ALT.md README.ALT.ru.md
%_sbindir/grommunio-admin
%_datadir/%name/
%dir %_sysconfdir/%name
%dir %_sysconfdir/%name/conf.d
%config(noreplace) %_sysconfdir/%name/config.yaml
%config(noreplace) %_sysconfdir/%name/api-config.ini
%dir %_sysconfdir/grommunio-admin-common
%dir %_sysconfdir/grommunio-admin-common/license
%_datadir/grommunio-admin-common/
%_datadir/bash-completion/completions/grommunio-admin
%_man1dir/grommunio-admin*.1*
%_unitdir/%name.service
%_unitdir/%name.socket
%_sysusersdir/%name.conf
%_tmpfilesdir/%name.conf
%attr(0700,grommunio,grommunio) %dir /var/lib/%name

%changelog
* Wed Dec 16 2026 Vitaly Lipatov <lav@altlinux.ru> 1.21-alt1
- initial build for ALT Sisyphus

