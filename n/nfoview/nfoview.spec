%define _unpackaged_files_terminate_build 1

Name: nfoview
Version: 2.2
Release: alt1

Summary: Viewer for NFO files

License: GPL-3.0-or-later
Group: File tools
Url: https://otsaloma.io/nfoview/
# Source-url: https://github.com/otsaloma/nfoview/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
%add_python3_path %_datadir/%name
AutoProv: nopython3
# gir-python.req generates unversioned dependencies; select the GTK4 ABI.
Requires: typelib(Gtk) = 4.0
# The dynamically loaded Cairo bridge is split from pygobject3-nox in ALT.
Requires: python3-module-pygobject3
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 rpm-build-gir gettext-tools
BuildRequires: python3-module-pygobject3 python3-module-pycairo libgtk4-gir
BuildRequires: python3-module-pytest xvfb-run fonts-ttf-dejavu
BuildRequires: desktop-file-utils

%description
NFO Viewer is a simple viewer for NFO files, which are ASCII art in the
CP437 codepage. It provides preset font and encoding settings, automatic
window sizing and clickable hyperlinks.

%prep
%setup

%build
%make_build PREFIX=%_prefix

%install
%makeinstall_std PREFIX=%_prefix
%find_lang %name

%check
xvfb-run -a python3 -m pytest -q nfoview
desktop-file-validate %buildroot%_desktopdir/io.otsaloma.nfoview.desktop

%files -f %name.lang
%doc AUTHORS.md NEWS.md README.md COPYING
%_bindir/%name
%_datadir/%name/
%_desktopdir/io.otsaloma.nfoview.desktop
%_iconsdir/hicolor/*/apps/io.otsaloma.nfoview*.svg
%_datadir/metainfo/io.otsaloma.nfoview.metainfo.xml
%_man1dir/%name.1*

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2-alt1
- initial build for Sisyphus (closes: #59863)

