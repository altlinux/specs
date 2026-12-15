%global _unpackaged_files_terminate_build 1

Name: ekphos
Version: 0.70.20
Release: alt1
Summary: Markdown research tool inspired by Obsidian
License: MIT
Group: File tools
URL: https://crates.io/crates/ekphos
VCS: https://github.com/nostacks/ekphos

ExcludeArch: %ix86

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%description
An open source, lightweight, fast, terminal-based
markdown research tool built with Rust.

%prep
%setup -a 1
%rust_prep

%build
%rust_build

%install
%rust_install
mkdir -p %buildroot%_datadir/%name
cp -r themes %buildroot%_datadir/%name

%check
%rust_test

%files
%_bindir/%name
%_datadir/%name
%doc LICENSE

%changelog
* Tue Dec 15 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.70.20-alt1
- Updated to version 0.70.20.

* Sat Oct 10 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.60.20-alt1
- Updated to version 0.60.20.

* Sat Oct 03 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.60.10-alt1
- Updated to version 0.60.10.

* Sun Sep 20 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.50.20-alt1
- Updated to version 0.50.20.

* Wed Jun 03 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.25.10-alt1
- Updated to version 0.25.10.

* Sun May 31 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.25.0-alt1
- Updated to version 0.25.0.

* Sat Apr 18 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.20.10-alt1
- Initial build for ALT.
