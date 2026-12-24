%global _unpackaged_files_terminate_build 1
%global bin_name mdt

Name: md-tui
Version: 0.13.0
Release: alt1
Summary: Markdown renderer in the terminal
License: AGPL-3.0
Group: File tools
URL: https://crates.io/crates/md-tui
VCS: https://github.com/henriklovhaug/md-tui

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%description
TUI application for viewing markdown files directly in your terminal.

%prep
%setup -a 1
%rust_prep

%build
%rust_build

%install
%rust_install %bin_name

%files
%_bindir/%bin_name
%doc LICENSE

%changelog
* Thu Dec 24 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.13.0-alt1
- Updated to version 0.13.0.

* Sat Oct 31 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.11.2-alt1
- Updated to version 0.11.2.

* Sun Oct 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.11.0-alt1
- Updated to version 0.11.0.

* Fri Sep 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.4-alt1
- Updated to version 0.10.4.

* Sun Jul 05 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.3-alt1
- Updated to version 0.10.3.

* Fri Jun 12 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.1-alt1
- Updated to version 0.10.1.

* Sat May 09 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.0-alt1
- Updated to version 0.10.0.

* Thu Mar 12 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.9.5-alt1
- Updated to version 0.9.5.

* Sun Mar 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.9.4-alt1
- Updated to version 0.9.4.

* Sun Nov 30 2025 Alexander Makeenkov <amakeenk@altlinux.org> 0.9.1-alt1
- Initial build for ALT.

