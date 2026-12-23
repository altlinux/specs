%define _unpackaged_files_terminate_build 1

Name: rpm-macros-electron
Version: 0.0.1
Release: alt1

Summary: RPM macros for packaging Electron applications
License: GPL-3.0-only
Group: Development/Other
BuildArch: noarch

Source0: electron.macros

%description
This package provides the list of architectures supported by Electron
for use in Electron and application spec files.

%install
install -Dpm644 %SOURCE0 %buildroot%_rpmmacrosdir/electron

%files
%_rpmmacrosdir/electron

%changelog
* Thu Dec 03 2026 Grant Makyan <karonus@altlinux.org> 0.0.1-alt1
- Initial build for ALT.
