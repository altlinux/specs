%define _unpackaged_files_terminate_build 1

Name:    mbr
Version: 1.2.2
Release: alt1

Summary: Master boot record manager
License: GPL-2.0-or-later
Group:   Other
Url:     https://salsa.debian.org/manty/mbr
VCS:     https://salsa.debian.org/manty/mbr.git

Source: %name-%version.tar
Patch1: tests-inst-1-compare-boundaries.patch
Patch2: tests-inst-3-skip-v2-params.patch

BuildRequires: libblkid-devel
BuildRequires: libmount-devel
BuildRequires: dev86
BuildRequires: xxd

%description
install-mbr: install a Master Boot Record with a small boot manager

%prep
%setup
%autopatch -p1

%build
%configure
%make_build

%install
%makeinstall_std

%check
%make_build check

%files
%doc NEWS README TODO COPYING ChangeLog AUTHORS
%_sbindir/install-mbr
%_man8dir/*.xz

%changelog
* Tue Dec 29 2026 Artem Semenov <savoptik@altlinux.org> 1.2.2-alt1
- Initial build fore sisyphus.
