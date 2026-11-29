%define _unpackaged_files_terminate_build 1

Name: archey4
Version: 4.15.0.0
Release: alt1

Summary: Simple system information tool for the terminal

License: GPL-3.0-only
Group: Monitoring
Url: https://github.com/HorlogeSkynet/archey4
# Source-url: https://github.com/HorlogeSkynet/archey4/archive/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
# Python modules are part of the application, not a public library.
AutoProv: no
# Upstream catches ImportError for its declared netifaces dependency.
%set_python3_req_method strict
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-distro python3-module-netifaces

%description
Archey4 displays system information alongside a distribution logo in the
terminal. It is a maintained fork of Archey, with configurable entries,
JSON output and optional screenshot support.

%prep
%setup

%build
# Render the manual reproducibly using the upstream release month.
sed -e 's/${DATE}/September 2024/' -e 's/${VERSION}/%version/' \
    archey.1 > dist/archey.1
%pyproject_build

%install
%pyproject_install
install -Dpm644 config.json %buildroot%_sysconfdir/%name/config.json
install -Dpm644 dist/archey.1 %buildroot%_man1dir/archey.1

%check
python3 -m unittest

%files
%doc LICENSE
%_docdir/%name/
%_bindir/archey
%_man1dir/archey.1*
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/config.json
%python3_sitelibdir/archey/
%python3_sitelibdir/%{pyproject_distinfo %name}/

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 4.15.0.0-alt1
- initial build for Sisyphus (closes: #27844)

