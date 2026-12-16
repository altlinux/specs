%define _unpackaged_files_terminate_build 1

Name: dysk
Version: 3.8.2
Release: alt1

Summary: A linux utility to get information on filesystems
License: MIT
Group: File tools
URL: https://dystroy.org/dysk/
VCS: https://github.com/Canop/dysk

Source: %name-%version.tar
Source1: vendor.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-build-rust

%description
A utility listing your mounted filesystems.

%prep
%setup -a 1 -q
%patch -p1

%rust_prep

%build
%rust_build

%install
%rust_install

%check
%rust_test

%files
%_bindir/*
%doc README.md CHANGELOG.md LICENSE

%changelog
* Mon Dec 14 2026 Sergey Savelev <medovi@altlinux.org> 3.8.2-alt1
- Initial build for Sisyphus.
