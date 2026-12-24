%define pypi_name pystray

Name: python3-module-pystray
Version: 0.19.5
Release: alt1
Summary: Provides systray integration

License: LGPL-3.0-or-later
Group: Development/Python3
URL: https://github.com/moses-palmer/pystray
# Source-url: https://github.com/moses-palmer/pystray/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch1: pystray-menu-none.patch

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%add_python3_req_skip AppKit Foundation PyObjCTools.MachSignals objc

%description
Provides systray integration for Python applications.

%prep
%setup
%patch1 -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/pystray/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Nov 24 2026 Vitaly Lipatov <lav@altlinux.ru> 0.19.5-alt1
- initial package; omit macOS-only runtime imports on Linux.

