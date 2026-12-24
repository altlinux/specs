%define pypi_name upnpclient

Name: python3-module-upnpclient
Version: 2.0.3
Release: alt1

Summary: uPnP client library for Python 3

License: MIT
Group: Development/Python3
URL: https://github.com/flyte/upnpclient
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-hatchling

%description
Python library for discovering and consuming uPnP devices and their
services.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/upnpclient/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Nov 24 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.3-alt1
- initial build for ALT Sisyphus.
