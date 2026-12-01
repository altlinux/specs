Name: searchmonkey
Version: 0.8.3
Release: alt1
Summary: Graphical file and content search using regular expressions

License: GPL-3.0-or-later
Group: File tools
Url: https://sourceforge.net/projects/searchmonkey/
# Source-url: https://downloads.sourceforge.net/project/searchmonkey/gSearchmonkey%%20GTK%%20%%28Gnome%%29/0.8.3%%20%%5Bstable%%5D/searchmonkey-%version.tar.gz
Source: %name-%version.tar
Patch0: searchmonkey-format.patch
Patch1: searchmonkey-declarations.patch

BuildRequires: gcc-c++ intltool
BuildRequires: pkgconfig(gtk+-2.0) pkgconfig(gthread-2.0)
BuildRequires: pkgconfig(libzip) pkgconfig(poppler-glib)

%description
Searchmonkey is a graphical equivalent of find and grep. It searches file
names and contents using regular expressions and displays matching text
without building an index. It can also search PDF and Office documents.

%prep
%setup
%patch0 -p1
%patch1 -p1

%build
%configure
%make_build

%install
%makeinstall_std
%find_lang %name

%files -f %name.lang
%_bindir/%name
%_desktopdir/%name.desktop
%_datadir/pixmaps/%name/
%_iconsdir/hicolor/*/apps/%name.png
%doc README COPYING.LESSER

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.8.3-alt1
- initial build for Sisyphus (closes: #49951)

