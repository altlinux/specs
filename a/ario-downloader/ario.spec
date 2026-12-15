%global _unpackaged_files_terminate_build 1
%def_with check

# https://bugzilla.altlinux.org/61365
# Name: ario
Name: ario-downloader
Version: 0.2.4
Release: alt1
Summary: Terminal download manager powered by aria2
License: MIT
Group: Networking/File transfer
URL: https://github.com/peymanAzad/ario
VCS: https://github.com/peymanAzad/ario

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

Requires: aria2

%description
Ario combines aria2 with a managed daemon, scheduled queues, and batch
clipboard import in one terminal workflow. It offers a terminal alternative
to web front-ends like AriaNg, supports HTTP/HTTPS alongside BitTorrent, and
keeps downloads and schedules running after you close the interface.

%prep
%setup -a1
%rust_prep

%build
%rust_build

%install
%rust_install ario ario_daemon
install -Dm 0644 man/ario.1 %buildroot%_man1dir/ario.1
install -Dm 0644 man/ario_daemon.1 %buildroot%_man1dir/ario_daemon.1

%check
%rust_test

%files
%_bindir/ario
%_bindir/ario_daemon
%_man1dir/ario.1.*
%_man1dir/ario_daemon.1.*

%changelog
* Tue Dec 15 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.4-alt1
- Initial build for ALT.
