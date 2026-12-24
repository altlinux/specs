Name: pdfarranger
Version: 1.14.0
Release: alt2
Url: https://github.com/pdfarranger/pdfarranger
Group: Publishing
License: GPLv3
BuildArch: noarch
# Source-url: https://github.com/pdfarranger/pdfarranger/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Summary: Split pdf documents and rotate, crop and rearrange their pages
Requires: python3-module-%name = %version-%release, python3-module-pikepdf

# Automatically added by buildreq on Fri Dec 01 2023
# optimized out: bash5 libgpg-error python3 python3-base python3-dev python3-module-pkg_resources python3-module-py3dephell python3-module-setuptools sh5
BuildRequires: python3-module-distutils-extra python3-module-pyproject-installer python3-module-wheel

BuildRequires: rpm-build-python3
# typelib() dependencies
BuildRequires: rpm-build-gir
BuildRequires: desktop-file-utils

%description
Pdfarranger is a small python-gtk application, which helps the user to
merge or split pdf documents and rotate, crop and rearrange their pages
using an interactive and intuitive graphical interface. It is a frontend
for pikepdf.

%package -n python3-module-%name
Summary: Supplemental module for %name
Group: Development/Python3
# gir-python.req ignores gi.require_version(): typelib(Gtk) can be GTK 4
Requires: typelib(Gtk) = 3.0
Requires: typelib(Gdk) = 3.0
# gi._gi_cairo is loaded by pygobject itself, there is no import to detect
Requires: python3-module-pygobject3
# poppler-glib converts the password to ISO-8859-1 and aborts without the module
Requires: glibc-gconv-modules
%description -n python3-module-%name
Supplemental module for %name, %summary

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
install -d %buildroot%_iconsdir
cp -a data/icons/* %buildroot/%_iconsdir/
desktop-file-install --dir %buildroot%_desktopdir \
	--add-category=Publishing \
	%buildroot%_desktopdir/com.github.jeromerobert.pdfarranger.desktop

%find_lang %name

%files -f %name.lang
%_bindir/*
%_desktopdir/*%{name}*.desktop
%_man1dir/*
%_datadir/metainfo/*%{name}*
%_datadir/%name
%_iconsdir/hicolor/*/*/*%{name}*

%files -n python3-module-%name
%python3_sitelibdir_noarch/*

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 1.14.0-alt2
- add dependency on GTK 3 typelibs, fix start error (closes: #53237)
- add dependency on python3-module-pygobject3 for cairo support,
  fix missing page thumbnails (closes: #60714)
- add dependency on glibc-gconv-modules, fix abort on opening a file
- add BuildRequires: rpm-build-gir (typelib dependencies)
- add Publishing category to desktop file (repocop)
- add BuildRequires: rpm-build-python3, desktop-file-utils

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 1.14.0-alt1
- new version 1.14.0

* Fri Apr 03 2026 Vitaly Lipatov <lav@altlinux.ru> 1.13.0-alt1
- new version 1.13.0 (ALT bug 58242)
- fix Source-url, switch to tar format in .gear/rules

* Fri Jul 25 2025 Vitaly Lipatov <lav@altlinux.ru> 1.12.1-alt1
- NMU: new version 1.12.1 (with rpmrb script)

* Fri Dec 01 2023 Fr. Br. George <george@altlinux.org> 1.10.1-alt1
- Autobuild version bump to 1.10.1

* Fri Oct 28 2022 Fr. Br. George <george@altlinux.org> 1.9.1-alt1
- Autobuild version bump to 1.9.1

* Sun Apr 17 2022 Fr. Br. George <george@altlinux.org> 1.8.2-alt1
- Autobuild version bump to 1.8.2

* Sat Jun 19 2021 Fr. Br. George <george@altlinux.ru> 1.7.1-alt1
- Autobuild version bump to 1.7.1

* Tue Dec 29 2020 Fr. Br. George <george@altlinux.ru> 1.6.2-alt1
- Initial build fo ALT

