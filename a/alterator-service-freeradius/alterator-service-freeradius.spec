%define _unpackaged_files_terminate_build 1

Name: alterator-service-freeradius
Version: 0.1
Release: alt1
Summary: Configure and manage FreeRADIUS 3 through Alterator
License: GPL-3.0-or-later
Group: System/Configuration/Other
BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools >= 61
BuildRequires(pre): rpm-macros-alterator
BuildRequires: alterator-entry
Requires: python3-module-%name = %version-%release
Requires: freeradius >= 3
Requires: freeradius-ldap
Requires: ca-certificates
Requires: systemd
Requires: alterator-module-executor >= 0.1.29
Requires: alterator-interface-service

%description
Service for managing FreeRADIUS 3 configuration through Alterator.

%package -n python3-module-%name
Summary: Python modules for the FreeRADIUS Alterator service
Group: Development/Python3

%description -n python3-module-%name
Python modules for the FreeRADIUS Alterator service.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
install -Dm644 alterator/service-freeradius.service %buildroot%_alterator_datadir/services/service-freeradius.service
install -Dm644 alterator/service-freeradius.backend %buildroot%_alterator_datadir/backends/service-freeradius.backend

%check
alterator-entry validate alterator/service-freeradius.service alterator/service-freeradius.backend

%files
%_bindir/service-freeradius
%_alterator_datadir/services/service-freeradius.service
%_alterator_datadir/backends/service-freeradius.backend

%files -n python3-module-%name
%python3_sitelibdir_noarch/alterator_freeradius/
%python3_sitelibdir_noarch/%{pyproject_distinfo alterator_service_freeradius}

%changelog
* Wed Dec 09 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.1-alt1
- Initial build.
