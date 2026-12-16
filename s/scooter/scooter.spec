%define _unpackaged_files_terminate_build 1

Name: scooter
Version: 0.10.0
Release: alt1

Summary: Interactive find-and-replace in the terminal
License: MIT
Group: File tools
URL: https://github.com/thomasschafer/scooter
VCS: https://github.com/thomasschafer/scooter

Source: %name-%version.tar
Source1: vendor.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-build-rust

%description
Scooter is an interactive find-and-replace terminal UI app.
By default it recursively searches through files in the current
directory, but can also be used to process text from stdin.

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
%doc README.md LICENSE
%_bindir/*

%changelog
* Mon Dec 14 2026 Sergey Savelev <medovi@altlinux.org> 0.10.0-alt1
- Initial build for Sisyphus.
