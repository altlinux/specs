Name: alt-sources-base
Version: 0.1.0
Release: alt1

Summary: Source descriptors for ALT repositories
License: GPL-2.0-or-later
Group: System/Configuration/Packaging
BuildArch: noarch

Source: %name-%version.tar

BuildRequires: rpm-macros-alterator
BuildRequires: alterator-entry >= 0.4.15

%description
Alterator source descriptors for ALT repositories and their mirrors.

%prep
%setup

%install
install -d %buildroot%_alterator_datadir/sources
install -m644 sources/*.source %buildroot%_alterator_datadir/sources/

install -D -m644 categories/altlinux.category \
	%buildroot%_alterator_datadir/categories/altlinux.category

%check
alterator-entry validate sources/*.source categories/*.category

%files
%_alterator_datadir/sources/*
%_alterator_datadir/categories/*

%changelog
* Fri Dec 11 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.1.0-alt1
- Init build.


