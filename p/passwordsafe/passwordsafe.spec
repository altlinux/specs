%define oname pwsafe

# The project is named pwsafe, which unfortunately clashes with another project
# by Nicolas S. Dade also called pwsafe.  However, to differentiate the two,
# this one is commonly packaged as passwordsafe.
Name: passwordsafe
Version: 1.26.1
Release: alt1
License: Artistic-2.0
Summary: A password database utility
Url: https://github.com/pwsafe/pwsafe
Group: File tools

# repacked https://github.com/pwsafe/pwsafe/archive/%version/pwsafe-%version.tar.gz
Source: pwsafe-%version.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake gcc-c++ libXt-devel libXtst-devel libcurl-devel libmagic-devel libqrencode4-devel libssl-devel libuuid-devel libwxBase3.2-devel libxerces-c-devel
%{?!_without_check:%{?!_disable_check:BuildPreReq: ctest libgtest-devel}}

%description
Password Safe is a password database utility. Like many other such
products, commercial and otherwise, it stores your passwords in an
encrypted file, allowing you to remember only one password (the "safe
combination"), instead of all the username/password combinations that
you use.

%package cli
Group: File tools
Summary: A password database utility - commandline interface

%description cli
Password Safe is a password database utility. Like many other such
products, commercial and otherwise, it stores your passwords in an
encrypted file, allowing you to remember only one password (the "safe
combination"), instead of all the username/password combinations that
you use.

This package holds the commandline interface for pwsafe.

%prep
%setup -n %oname-%version
%patch -p1

chmod a-x docs/*.md

%build
%cmake \
	-DGTEST_BUILD:BOOL=OFF \
	-DINSTALL_GTEST:BOOL=OFF \
	#

%cmake_build

%install
%cmakeinstall_std

%find_lang pwsafe

%check
export LC_ALL=C.UTF-8
%ctest

%define _unpackaged_files_terminate_build 1
%set_verify_elf_method strict

%files -f pwsafe.lang
%doc README.md docs/ReleaseNotes.md docs/ChangeLog.txt LICENSE install/copyright
%_bindir/pwsafe
%_datadir/applications/pwsafe.desktop
%_datadir/metainfo/org.pwsafe.pwsafe.metainfo.xml
%_datadir/icons/hicolor/48x48/apps/pwsafe.png
%_datadir/icons/hicolor/128x128/apps/pwsafe.png
%_man1dir/pwsafe.1*
%_man1dir/pwsafe-cli.1*
%_datadir/passwordsafe/

%files cli
%doc README.md docs/ReleaseNotes.md docs/ChangeLog.txt LICENSE install/copyright
%_bindir/pwsafe-cli

%changelog
* Tue Dec 08 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.26.1-alt1
- Initial build.
